from django.contrib import admin

from .models import (
    TimeSlot,
    Timetable,
)


admin.site.register(TimeSlot)
admin.site.register(Timetable)