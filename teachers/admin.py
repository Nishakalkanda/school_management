from django.contrib import admin
from .models import Teacher, TeacherAssignment


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):

    list_display = (
        "employee_id",
        "user",
        "subject",
        "phone",
        "is_active",
    )

    search_fields = (
        "employee_id",
        "user__first_name",
        "user__last_name",
    )


@admin.register(TeacherAssignment)
class TeacherAssignmentAdmin(admin.ModelAdmin):

    list_display = (
        "teacher",
        "school_class",
        "section",
        "is_active",
    )

    list_filter = (
        "school_class",
        "section",
    )