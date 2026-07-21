from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.shortcuts import get_object_or_404
from attendance.services import AttendanceService
from homework.models import Homework
from homework.services import HomeworkService
from .forms import StudentCreateForm
from .models import Student
from .services import StudentService
from django.db.models import Q
from django.core.paginator import Paginator


from django.core.paginator import Paginator
from django.db.models import Q


@login_required
def student_list(request):

    search = request.GET.get("search", "")

    students = Student.objects.select_related(
        "user",
        "school_class",
        "section",
    )

    if search:
        students = students.filter(
            Q(admission_number__icontains=search)
            | Q(user__first_name__icontains=search)
            | Q(user__last_name__icontains=search)
        )

    students = students.order_by("admission_number")

    paginator = Paginator(students, 5)   # 5 students per page

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "students/student_list.html",
        {
            "page_obj": page_obj,
            "search": search,
        },
    )

   

@login_required
def student_deactivate(request, pk):

    student = get_object_or_404(
        Student,
        pk=pk,
    )

    StudentService.deactivate_student(student)

    messages.success(
        request,
        "Student deactivated successfully.",
    )

    return redirect("students:list")
   
    

@login_required
def student_create(request):

    if request.method == "POST":

        form = StudentCreateForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():

            data = form.cleaned_data

            data["photo"] = request.FILES.get("photo")

            StudentService.create_student(data)

            messages.success(
                request,
                "Student created successfully.",
            )

            return redirect("students:list")

    else:

        form = StudentCreateForm()

    return render(
        request,
        "students/student_create.html",
        {
            "form": form,
        },
    )
    
    

@login_required
def student_detail(request, pk):

    student = get_object_or_404(
        Student.objects.select_related(
            "user",
            "school_class",
            "section",
        ),
        pk=pk,
    )

    attendance = AttendanceService.get_student_attendance(student)

    summary = AttendanceService.get_student_attendance_summary(student)

    return render(
        request,
        "students/student_detail.html",
        {
            "student": student,
            "attendance": attendance,
            "summary": summary,
        },
    ) 


@login_required
def student_update(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":

        form = StudentCreateForm(
            request.POST,
            request.FILES,
            instance=student,
            user=student.user,
        )

        if form.is_valid():

            data = form.cleaned_data
            data["photo"] = request.FILES.get("photo")

            StudentService.update_student(student, data)

            messages.success(
                request,
                "Student updated successfully.",
            )

            return redirect("students:list")

    else:

        form = StudentCreateForm(
            instance=student,
            user=student.user,
        )

    return render(
        request,
        "students/student_create.html",
        {
            "form": form,
        },
    )    
    
    

@login_required
def student_homework_list(request):

    student = Student.objects.select_related(
        "user",
        "school_class",
        "section",
    ).get(user=request.user)

    homeworks = HomeworkService.get_student_homework(student)

    return render(
        request,
        "homework/student_homework_list.html",
        {
            "student": student,
            "homeworks": homeworks,
        },
    )
    
    
    
@login_required
def student_homework_detail(request, pk):

    student = Student.objects.get(user=request.user)

    homework = get_object_or_404(
        Homework,
        pk=pk,
        school_class=student.school_class,
        section=student.section,
        is_active=True,
    )

    return render(
        request,
        "homework/student_homework_detail.html",
        {
            "homework": homework,
        },
    )
        