from django.db import models
from django.conf import settings
from academics.models import Subject
from academics.models import SchoolClass, Section
from core.models import TimeStampedModel, ActiveModel
from core.utils import generate_code

class Teacher(TimeStampedModel, ActiveModel):
    GENDER_CHOICES = (
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other"),
    )

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="teacher_profile"
    )

    employee_id = models.CharField(
        max_length=20,
        unique=True,
        editable=False,
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.PROTECT,
        related_name="teachers",
    )

    qualification = models.CharField(
        max_length=200
    )

    experience = models.PositiveIntegerField(
        help_text="Experience in Years"
    )

    joining_date = models.DateField()

    phone = models.CharField(
        max_length=15
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
    )

    address = models.TextField()
    
    photo = models.ImageField(
    upload_to="teachers/",
    blank=True,
    null=True,
)

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.employee_id} - {self.user.get_full_name()}"
    
    
    


class TeacherAssignment(models.Model):

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name="assignments",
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

    is_active = models.BooleanField(
        default=True,
    )

    class Meta:

        constraints = [

            models.UniqueConstraint(
                fields=[
                    "teacher",
                    "school_class",
                    "section",
                    "subject",
                ],
                name="unique_teacher_assignment",
            )

        ]

    def __str__(self):

        return (
            f"{self.teacher} | "
            f"{self.subject} | "
            f"{self.school_class}-{self.section}"
        )

def save(self, *args, **kwargs):

    if not self.employee_id:
        self.employee_id = generate_code(
            "EMP",
            Teacher,
            "employee_id"
        )

    super().save(*args, **kwargs)