from django.db import models

from academics.models import SchoolClass, Section
from core.models import TimeStampedModel, ActiveModel
from students.models import Student
from teachers.models import Teacher


class Attendance(TimeStampedModel, ActiveModel):

    class Session(models.TextChoices):
        MORNING = "Morning", "Morning"
        EVENING = "Evening", "Evening"

    class Status(models.TextChoices):
        PRESENT = "Present", "Present"
        ABSENT = "Absent", "Absent"
        LEAVE = "Leave", "Leave"
        LATE = "Late", "Late"

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="attendance",
    )

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.PROTECT,
    )

    section = models.ForeignKey(
        Section,
        on_delete=models.PROTECT,
    )

    date = models.DateField()

    session = models.CharField(
        max_length=10,
        choices=Session.choices,
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
    )

    remarks = models.TextField(
        blank=True,
    )

    class Meta:
        ordering = ["-date"]

        constraints = [
            models.UniqueConstraint(
                fields=["student", "date", "session"],
                name="unique_student_attendance",
            )
        ]

    def __str__(self):
        return (
            f"{self.student} - {self.date} - {self.status}"
        )