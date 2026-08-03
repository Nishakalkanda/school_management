from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.core.paginator import Paginator
from openpyxl import Workbook

from academics.models import SchoolClass, Section
from attendance.services import AttendanceService
from students.models import Student
from teachers.models import Teacher

from .forms import AttendanceFilterForm, AttendanceSearchForm, AttendanceUpdateForm, DailyAttendanceReportForm, MonthlyAttendanceReportForm


@login_required
def mark_attendance(request):

    students = None

    form = AttendanceFilterForm(request.GET or None)
    
    if request.method == "POST":

        school_class = SchoolClass.objects.get(
            id=request.POST["school_class"]
        )

        section = Section.objects.get(
            id=request.POST["section"]
        )

        attendance_data = {}

        students = Student.objects.filter(
            school_class=school_class,
            section=section,
            is_active=True,
        )

        for student in students:

            attendance_data[str(student.id)] = request.POST.get(
                f"status_{student.id}"
            )

        teacher = Teacher.objects.get(user=request.user)

        try:

            AttendanceService.save_attendance(
                teacher=teacher,
                school_class=school_class,
                section=section,
                date=request.POST["date"],
                session=request.POST["session"],
                attendance_data=attendance_data,
            )

            messages.success(
                request,
                "Attendance saved successfully."
            )

        except ValueError as e:

            messages.error(request, str(e))

    if form.is_valid():

        school_class = form.cleaned_data["school_class"]
        section = form.cleaned_data["section"]

        students = Student.objects.filter(
            school_class=school_class,
            section=section,
            is_active=True,
        ).select_related("user").order_by("roll_number")

    return render(
        request,
        "attendance/mark_attendance.html",
        {
            "form": form,
            "students": students,
        },
    )




@login_required
def attendance_list(request):

    form = AttendanceSearchForm(request.GET or None)

    filters = {}

    if form.is_valid():
        filters = form.cleaned_data

    attendance = AttendanceService.get_attendance_list(filters)

    paginator = Paginator(attendance, 20)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "attendance/attendance_list.html",
        {
            "form": form,
            "page_obj": page_obj,
        },
    )


@login_required
def attendance_update(request, pk):

    attendance = AttendanceService.get_attendance(pk)

    if request.method == "POST":

        form = AttendanceUpdateForm(
            request.POST,
            instance=attendance,
        )

        if form.is_valid():

            AttendanceService.update_attendance(
                attendance,
                form.cleaned_data,
            )

            messages.success(
                request,
                "Attendance updated successfully.",
            )

            return redirect("attendance:list")

    else:

        form = AttendanceUpdateForm(
            instance=attendance,
        )

    return render(
        request,
        "attendance/attendance_update.html",
        {
            "form": form,
            "attendance": attendance,
        },
    )        
    


@login_required
def daily_attendance_report(request):

    report = None

    summary = {
        "present": 0,
        "absent": 0,
        "leave": 0,
        "late": 0,
        "total": 0,
    }
    form = DailyAttendanceReportForm(
        request.GET or None,
    )

    if form.is_valid():

        report = AttendanceService.get_daily_report(
            date=form.cleaned_data["date"],
            school_class=form.cleaned_data["school_class"],
            section=form.cleaned_data["section"],
        )
        
        summary["present"] = report.filter(status="Present").count()

        summary["absent"] = report.filter(status="Absent").count()

        summary["leave"] = report.filter(status="Leave").count()

        summary["late"] = report.filter(status="Late").count()

        summary["total"] = report.count()

    return render(
    request,
    "attendance/daily_report.html",
    {
        "form": form,
        "report": report,
        "summary": summary,
    },
)
    
    
    
@login_required
def monthly_attendance_report(request):

    report = None

    form = MonthlyAttendanceReportForm(
        request.GET or None,
    )

    if form.is_valid():

        report = AttendanceService.get_monthly_report(
            month=form.cleaned_data["month"],
            school_class=form.cleaned_data["school_class"],
            section=form.cleaned_data["section"],
        )

    return render(
        request,
        "attendance/monthly_report.html",
        {
            "form": form,
            "report": report,
        },
    )    
    
    
@login_required
def student_attendance_list(request):

    student = get_object_or_404(
        Student,
        user=request.user,
    )
    attendance = AttendanceService.get_student_attendance(student)

    summary = AttendanceService.get_student_attendance_summary(student)

    return render(
        request,
        "attendance/student_attendance_list.html",
        {
            "attendance": attendance,
            "summary": summary,
        },
    )    
    
    
    
@login_required
def export_daily_attendance_excel(request):

    date = request.GET.get("date")
    school_class = request.GET.get("school_class")
    section = request.GET.get("section")

    report = AttendanceService.get_daily_report(
        date=date,
        school_class=SchoolClass.objects.get(pk=school_class),
        section=Section.objects.get(pk=section),
    )

    workbook = Workbook()

    sheet = workbook.active

    sheet.title = "Daily Attendance"

    headers = [
        "Roll No",
        "Student",
        "Status",
        "Teacher",
    ]

    for column, header in enumerate(headers, start=1):

        sheet.cell(row=1, column=column).value = header

    row = 2

    for attendance in report:

        sheet.cell(row=row, column=1).value = attendance.student.roll_number

        sheet.cell(row=row, column=2).value = attendance.student.user.get_full_name()

        sheet.cell(row=row, column=3).value = attendance.status

        sheet.cell(row=row, column=4).value = attendance.teacher.user.get_full_name()

        row += 1

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    response["Content-Disposition"] = (
        f'attachment; filename="daily_attendance_{date}.xlsx"'
    )

    workbook.save(response)

    return response    