from django.urls import path

from . import views

app_name = "attendance"

urlpatterns = [
    path("", views.attendance_list, name="list"),
    path("mark/", views.mark_attendance, name="mark"),
    # path("report/", views.attendance_report, name="report"),
    path("list/", views.attendance_list, name="list"),
    path("<int:pk>/edit/", views.attendance_update, name="update"),
    path("reports/daily/", views.daily_attendance_report, name="daily_report"),
    path("reports/monthly/",views.monthly_attendance_report,name="monthly_report"),
    path(
        "student/",
        views.student_attendance_list,
        name="student_list",
    ),
    path(
    "reports/daily/export/",
    views.export_daily_attendance_excel,
    name="daily_export_excel",
),

]