from datetime import date, datetime

from django.db.models import Count, Q

from assignments.models import Assignment, AssignmentSubmission
from attendance.models import Attendance
from homework.models import Homework
from notices.models import Notice
from students.models import Student
from teachers.models import TeacherAssignment
from timetable.models import Timetable
from notices.services import NoticeService

class DashboardService:

    @staticmethod
    def get_teacher_dashboard(teacher):

        teacher_assignments = TeacherAssignment.objects.filter(
            teacher=teacher,
            is_active=True,
        )
        
        latest_notices = NoticeService.get_latest_notices(
            teacher.user,
        )
        
        latest_notices = Notice.objects.filter(
            is_active=True,
        ).order_by(
            "-created_at",
        )[:5]

        class_count = teacher_assignments.count()

        student_filter = Q()

        for assignment in teacher_assignments:

            student_filter |= Q(
                school_class=assignment.school_class,
                section=assignment.section,
            )

        students = Student.objects.filter(student_filter).select_related(
            "user",
            "school_class",
            "section",
        )

        student_count = students.count()

        class_data = []

        for assignment in teacher_assignments:

            total_students = Student.objects.filter(
                school_class=assignment.school_class,
                section=assignment.section,
            ).count()

            class_data.append(
                {
                    "school_class": assignment.school_class,
                    "section": assignment.section,
                    "student_count": total_students,
                }
            )

        homework_count = Homework.objects.filter(
            teacher=teacher,
        ).count()

        assignment_count = Assignment.objects.filter(
            teacher=teacher,
        ).count()
        
        attendance_today = (
            Attendance.objects.filter(
                teacher=teacher,
                date=date.today(),
                is_active=True,
            )
            .values(
                "school_class",
                "section",
            )
            .distinct()
            .count()
        )
        
        pending_reviews = AssignmentSubmission.objects.filter(
            assignment__teacher=teacher,
            status=AssignmentSubmission.Status.SUBMITTED,
            is_active=True,
        ).count()
        
        recent_submissions = AssignmentSubmission.objects.filter(
            assignment__teacher=teacher,
            is_active=True,
        ).select_related(
            "student__user",
            "assignment",
        ).order_by(
            "-submitted_at",
        )[:5]
        
        current_day = datetime.today().strftime("%A")
        
        today_classes = Timetable.objects.filter(
            teacher=teacher,
            day=current_day,
            is_active=True,
        ).select_related(
            "school_class",
            "section",
            "subject",
            "time_slot",
        )
        print(today_classes)

        return {
            "teacher": teacher,
            "class_count": class_count,
            "student_count": student_count,
            "homework_count": homework_count,
            "assignment_count": assignment_count,
            "attendance_today": attendance_today,
            "pending_reviews": pending_reviews,
            "classes": class_data,
            "students": students,
            "recent_submissions": recent_submissions,
            "today_classes": today_classes,
            "latest_notices": latest_notices,
        }