from django.contrib import admin

# Register your models here.
from .models import AcademicYear, SchoolClass, Section, Subject


admin.site.register(AcademicYear)
admin.site.register(SchoolClass)
admin.site.register(Section)
admin.site.register(Subject)