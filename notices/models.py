from django.db import models

from accounts.models import User
from core.models import TimeStampedModel, ActiveModel


class Notice(TimeStampedModel, ActiveModel):

    class NoticeFor(models.TextChoices):

        ALL = "ALL", "All"

        TEACHER = "TEACHER", "Teacher"

        STUDENT = "STUDENT", "Student"

    title = models.CharField(
        max_length=200,
    )

    description = models.TextField()

    notice_for = models.CharField(
        max_length=20,
        choices=NoticeFor.choices,
        default=NoticeFor.ALL,
    )

    start_date = models.DateField()

    end_date = models.DateField()

    attachment = models.FileField(
        upload_to="notices/",
        blank=True,
        null=True,
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )

    class Meta:

        ordering = [
            "-created_at",
        ]

    def __str__(self):

        return self.title