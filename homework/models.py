from django.db import models

from academics.models import SchoolClass, Section, Subject
from teachers.models import Teacher
from core.models import TimeStampedModel, ActiveModel


class Homework(TimeStampedModel, ActiveModel):

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name="homeworks",
    )

    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.CASCADE,
    )

    section = models.ForeignKey(
        Section,
        on_delete=models.CASCADE,
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
    )

    title = models.CharField(
        max_length=200,
    )

    description = models.TextField()

    attachment = models.FileField(
        upload_to="homework/",
        blank=True,
        null=True,
    )

    homework_date = models.DateField()

    submission_date = models.DateField()

    class Meta:

        ordering = [
            "-homework_date",
        ]

    def __str__(self):

        return self.title