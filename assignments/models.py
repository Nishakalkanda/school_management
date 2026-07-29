from django.db import models

from academics.models import (
    SchoolClass,
    Section,
    Subject,
)

from students.models import Student
from teachers.models import Teacher

from core.models import (
    TimeStampedModel,
    ActiveModel,
)


class Assignment(TimeStampedModel, ActiveModel):

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name="academic_assignments",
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
        upload_to="assignments/",
        blank=True,
        null=True,
    )

    total_marks = models.PositiveIntegerField()

    assigned_date = models.DateField()

    due_date = models.DateField()

    class Meta:

        ordering = [
            "-assigned_date",
        ]

    def __str__(self):

        return self.title
    

class AssignmentSubmission(
    TimeStampedModel,
    ActiveModel,
):

    class Status(models.TextChoices):

        SUBMITTED = "Submitted", "Submitted"

        REVIEWED = "Reviewed", "Reviewed"

    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE,
        related_name="submissions",
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="assignment_submissions",
    )

    solution = models.FileField(
        upload_to="assignment_solutions/",
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True,
    )

    marks_obtained = models.PositiveIntegerField(
        null=True,
        blank=True,
    )
    
    answer_text = models.TextField(
        blank=True,
        null=True,
    )

    remarks = models.TextField(
        blank=True,
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.SUBMITTED,
    )

    class Meta:

        constraints = [

            models.UniqueConstraint(

                fields=[
                    "assignment",
                    "student",
                ],

                name="unique_assignment_submission",
            )

        ]    