from django.conf import settings
from django.db import models

from academics.models import SchoolClass, Section
from core.models import ActiveModel, TimeStampedModel


class Student(TimeStampedModel, ActiveModel):

    GENDER_CHOICES = (
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other"),
    )

    BLOOD_GROUP_CHOICES = (
        ("A+", "A+"),
        ("A-", "A-"),
        ("B+", "B+"),
        ("B-", "B-"),
        ("AB+", "AB+"),
        ("AB-", "AB-"),
        ("O+", "O+"),
        ("O-", "O-"),
    )

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="student_profile",
    )

    admission_number = models.CharField(
        max_length=20,
        unique=True,
        editable=False,
    )

    roll_number = models.PositiveIntegerField()

    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.PROTECT,
        related_name="students",
    )

    section = models.ForeignKey(
        Section,
        on_delete=models.PROTECT,
        related_name="students",
    )

    father_name = models.CharField(max_length=100)

    father_mobile = models.CharField(max_length=15)

    mother_name = models.CharField(max_length=100)

    mother_mobile = models.CharField(max_length=15)

    parent_email = models.EmailField(blank=True)

    dob = models.DateField()

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
    )

    blood_group = models.CharField(
        max_length=5,
        choices=BLOOD_GROUP_CHOICES,
        blank=True,
    )

    address = models.TextField()

    emergency_contact = models.CharField(max_length=15)

    admission_date = models.DateField()

    photo = models.ImageField(
        upload_to="students/",
        blank=True,
        null=True,
    )

    def __str__(self):
        return f"{self.admission_number} - {self.user.get_full_name()}"