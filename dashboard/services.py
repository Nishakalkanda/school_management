from django.db.models import Count, Q

from assignments.models import Assignment
from homework.models import Homework
from students.models import Student
from teachers.models import TeacherAssignment


class DashboardService:

    @staticmethod
    def get_teacher_dashboard(teacher):

        teacher_assignments = TeacherAssignment.objects.filter(
            teacher=teacher,
            is_active=True,
        )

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

        return {
            "teacher": teacher,
            "class_count": class_count,
            "student_count": student_count,
            "homework_count": homework_count,
            "assignment_count": assignment_count,
            "classes": class_data,
            "students": students,
        }