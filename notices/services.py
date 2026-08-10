from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone

from .models import Notice


class NoticeService:


    @staticmethod
    def get_notice_list(user):

        notices = Notice.objects.filter(
            is_active=True,
        )

        if user.role != "ADMIN":

            today = timezone.now().date()

            notices = notices.filter(
                start_date__lte=today,
                end_date__gte=today,
            )

            if user.role == "TEACHER":

                notices = notices.filter(
                    notice_for__in=[
                        Notice.NoticeFor.ALL,
                        Notice.NoticeFor.TEACHER,
                    ]
                )

            elif user.role == "STUDENT":

                notices = notices.filter(
                    notice_for__in=[
                        Notice.NoticeFor.ALL,
                        Notice.NoticeFor.STUDENT,
                    ]
                )

        return notices.select_related(
            "created_by",
        )

    @staticmethod
    def get_notice(pk):

        return get_object_or_404(
            Notice,
            pk=pk,
            is_active=True,
        )

    @staticmethod
    @transaction.atomic
    def create_notice(
        user,
        data,
    ):

        return Notice.objects.create(
            created_by=user,
            **data,
        )

    @staticmethod
    @transaction.atomic
    def update_notice(
        notice,
        data,
    ):

        for key, value in data.items():

            setattr(
                notice,
                key,
                value,
            )

        notice.save()

        return notice

    @staticmethod
    @transaction.atomic
    def delete_notice(
        notice,
    ):

        notice.is_active = False

        notice.save()
        
        


    @staticmethod
    def get_latest_notices(user, limit=5):

        today = timezone.now().date()

        notices = Notice.objects.filter(
            is_active=True,
            start_date__lte=today,
            end_date__gte=today,
        )

        if user.role == "TEACHER":

            notices = notices.filter(
                notice_for__in=[
                    Notice.NoticeFor.ALL,
                    Notice.NoticeFor.TEACHER,
                ]
            )

        elif user.role == "STUDENT":

            notices = notices.filter(
                notice_for__in=[
                    Notice.NoticeFor.ALL,
                    Notice.NoticeFor.STUDENT,
                ]
            )

        return notices.order_by(
            "-created_at",
        )[:limit]   