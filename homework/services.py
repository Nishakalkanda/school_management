from django.db import transaction

from .models import Homework


class HomeworkService:

    @staticmethod
    @transaction.atomic
    def create_homework(teacher, data):

        return Homework.objects.create(
            teacher=teacher,
            **data,
        )

    @staticmethod
    def get_homework(pk):

        return Homework.objects.select_related(
            "teacher__user",
            "school_class",
            "section",
            "subject",
        ).get(
            pk=pk,
            is_active=True,
        )

    @staticmethod
    def get_homework_list():

        return Homework.objects.filter(
            is_active=True,
        ).select_related(
            "teacher__user",
            "school_class",
            "section",
            "subject",
        )

    @staticmethod
    @transaction.atomic
    def update_homework(homework, data):

        for key, value in data.items():
            setattr(homework, key, value)

        homework.save()

        return homework

    @staticmethod
    @transaction.atomic
    def delete_homework(homework):

        homework.is_active = False

        homework.save()
        
    
    @staticmethod
    def get_student_homework(student):

        return (
            Homework.objects.filter(
                school_class=student.school_class,
                section=student.section,
                is_active=True,
            )
            .select_related(
                "teacher__user",
                "subject",
            )
            .order_by("-homework_date")
        )    