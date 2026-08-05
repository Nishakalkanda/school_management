from django.db import models


from academics.models import (SchoolClass,Section,Subject,)
from teachers.models import Teacher
from core.models import TimeStampedModel, ActiveModel

class TimeSlot(models.Model):

    period_name = models.CharField(
        max_length=20,
    )

    start_time = models.TimeField()

    end_time = models.TimeField()

    class Meta:
        ordering = ["start_time"]

    def __str__(self):
        return f"{self.period_name} ({self.start_time} - {self.end_time})"
    
    
    

class Timetable(TimeStampedModel, ActiveModel):

    class WeekDay(models.TextChoices):

        MONDAY = "Monday", "Monday"

        TUESDAY = "Tuesday", "Tuesday"

        WEDNESDAY = "Wednesday", "Wednesday"

        THURSDAY = "Thursday", "Thursday"

        FRIDAY = "Friday", "Friday"

        SATURDAY = "Saturday", "Saturday"

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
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

    day = models.CharField(
        max_length=20,
        choices=WeekDay.choices,
    )

    time_slot = models.ForeignKey(
        TimeSlot,
        on_delete=models.CASCADE,
    )

    room_number = models.CharField(
        max_length=20,
        blank=True,
    )

    class Meta:

        ordering = [
            "day",
            "time_slot",
        ]

        constraints = [

            models.UniqueConstraint(

                fields=[
                    "school_class",
                    "section",
                    "day",
                    "time_slot",
                ],

                name="unique_class_timetable",
            ),

            models.UniqueConstraint(

                fields=[
                    "teacher",
                    "day",
                    "time_slot",
                ],

                name="unique_teacher_timetable",
            ),

        ]

    def __str__(self):

        return (
            f"{self.day} | "
            f"{self.school_class}-{self.section} | "
            f"{self.subject}"
        )
    