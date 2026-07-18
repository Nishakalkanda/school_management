from django.db import models

# Create your models here.
class AcademicYear(models.Model):
    start_year = models.PositiveIntegerField()
    end_year = models.PositiveIntegerField()
    is_current = models.BooleanField(default=False)

    class Meta:
        ordering = ["-start_year"]

    def __str__(self):
        return f"{self.start_year}-{self.end_year}"
    


class SchoolClass(models.Model):
    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.CASCADE,
        related_name="classes"
    )

    name = models.CharField(max_length=50)

    class_teacher = models.ForeignKey(
        "accounts.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={"role": "TEACHER"},
        related_name="class_teacher_for"
    )

    def __str__(self):
        return self.name    
    
    

class Section(models.Model):
    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.CASCADE,
        related_name="sections"
    )

    name = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.school_class.name} - {self.name}"    
    
    

class Subject(models.Model):
    code = models.CharField(max_length=20, unique=True)

    name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name    