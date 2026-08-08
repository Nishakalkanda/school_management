from django.contrib import admin

from .models import Notice


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "notice_for",
        "start_date",
        "end_date",
        "is_active",
    )

    list_filter = (
        "notice_for",
        "is_active",
    )

    search_fields = (
        "title",
    )