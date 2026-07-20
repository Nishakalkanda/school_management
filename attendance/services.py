from django.db import transaction

from academics.models import SchoolClass, Section
from students.models import Student
from teachers.models import Teacher
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import Attendance


class AttendanceService:

    @staticmethod
    @transaction.atomic
    def save_attendance(
        *,
        teacher: Teacher,
        school_class: SchoolClass,
        section: Section,
        date,
        session: str,
        attendance_data: dict,
    ):

        # Prevent duplicate attendance
        if Attendance.objects.filter(
            school_class=school_class,
            section=section,
            date=date,
            session=session,
            is_active=True,
        ).exists():
            raise ValueError(
                "Attendance has already been marked for this class and session."
            )

        students = Student.objects.filter(
            school_class=school_class,
            section=section,
            is_active=True,
        )

        attendance_objects = []

        for student in students:

            status = attendance_data.get(
                str(student.id),
                Attendance.Status.PRESENT,
            )

            attendance_objects.append(
                Attendance(
                    student=student,
                    teacher=teacher,
                    school_class=school_class,
                    section=section,
                    date=date,
                    session=session,
                    status=status,
                )
            )

        Attendance.objects.bulk_create(attendance_objects)

        return len(attendance_objects)
    
    @staticmethod
    def get_attendance_list():

        return (
            Attendance.objects.select_related(
                "student__user",
                "teacher__user",
                "school_class",
                "section",
            )
            .filter(is_active=True)
            .order_by("-date")
        )

    @staticmethod
    def get_attendance(pk):

        return get_object_or_404(
            Attendance.objects.select_related(
                "student__user",
                "teacher__user",
                "school_class",
                "section",
            ),
            pk=pk,
            is_active=True,
        )


    @staticmethod
    def update_attendance(attendance, data):

        attendance.status = data["status"]
        attendance.remarks = data["remarks"]

        attendance.save(
            update_fields=[
                "status",
                "remarks",
                "updated_at",
            ]
        )

        return attendance
    
    
    @staticmethod
    def get_daily_report(
        *,
        date,
        school_class,
        section,
    ):

        return (
            Attendance.objects.select_related(
                "student__user",
                "teacher__user",
            )
            .filter(
                date=date,
                school_class=school_class,
                section=section,
                is_active=True,
            )
            .order_by(
                "student__roll_number",
            )
        )
        
        

    @staticmethod
    def get_attendance_list(filters=None):

        attendance = (
            Attendance.objects.select_related(
                "student__user",
                "teacher__user",
                "school_class",
                "section",
            )
            .filter(is_active=True)
            .order_by("-date")
        )

        if not filters:
            return attendance

        if filters.get("date"):
            attendance = attendance.filter(
                date=filters["date"]
            )

        if filters.get("school_class"):
            attendance = attendance.filter(
                school_class=filters["school_class"]
            )

        if filters.get("section"):
            attendance = attendance.filter(
                section=filters["section"]
            )

        if filters.get("status"):
            attendance = attendance.filter(
                status=filters["status"]
            )

        if filters.get("student"):
            attendance = attendance.filter(
                Q(student__user__first_name__icontains=filters["student"])
                |
                Q(student__user__last_name__icontains=filters["student"])
            )

        return attendance   
    
    
    
    @staticmethod
    def get_monthly_report(
        *,
        month,
        school_class,
        section,
    ):

        students = Student.objects.filter(
            school_class=school_class,
            section=section,
            is_active=True,
        ).select_related("user")

        report = []

        for student in students:

            attendance = Attendance.objects.filter(
                student=student,
                date__year=month.year,
                date__month=month.month,
            )

            present = attendance.filter(
                status=Attendance.Status.PRESENT
            ).count()

            absent = attendance.filter(
                status=Attendance.Status.ABSENT
            ).count()

            leave = attendance.filter(
                status=Attendance.Status.LEAVE
            ).count()

            late = attendance.filter(
                status=Attendance.Status.LATE
            ).count()

            total = attendance.count()

            percentage = 0

            if total:

                percentage = round(
                    (present / total) * 100,
                    2,
                )

            report.append(
                {
                    "student": student,
                    "present": present,
                    "absent": absent,
                    "leave": leave,
                    "late": late,
                    "total": total,
                    "percentage": percentage,
                }
            )

        return report   
    
    
    @staticmethod
    def get_student_attendance(student):

        return (
            Attendance.objects.filter(
                student=student,
                is_active=True,
            )
            .select_related("teacher__user")
            .order_by("-date", "-session")
        )
        
        
    @staticmethod
    def get_student_attendance_summary(student):

        attendance = Attendance.objects.filter(
            student=student,
            is_active=True,
        )

        present = attendance.filter(
            status=Attendance.Status.PRESENT
        ).count()

        absent = attendance.filter(
            status=Attendance.Status.ABSENT
        ).count()

        leave = attendance.filter(
            status=Attendance.Status.LEAVE
        ).count()

        late = attendance.filter(
            status=Attendance.Status.LATE
        ).count()

        total = attendance.count()

        percentage = round((present / total) * 100, 2) if total else 0

        return {
            "present": present,
            "absent": absent,
            "leave": leave,
            "late": late,
            "total": total,
            "percentage": percentage,
        }    