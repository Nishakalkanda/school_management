from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        "admission_number",
        "user",
        "school_class",
        "section",
        "roll_number",
    )

    search_fields = (
        "admission_number",
        "user__first_name",
        "user__last_name",
    )

    list_filter = (
        "school_class",
        "section",
        "gender",
    )