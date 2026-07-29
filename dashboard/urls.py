from django.urls import path
from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.dashboard, name="home"),
    path("admin/", views.admin_dashboard, name="admin"),
    path("teacher/", views.teacher_dashboard, name="teacher"),
    path("student/", views.student_dashboard, name="student"),
]