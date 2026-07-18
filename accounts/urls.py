from django.urls import path

from .views import (
    login_view,
    admin_dashboard,
    logout_view,
    teacher_dashboard,
    student_dashboard,
)

urlpatterns = [
    path("", login_view, name="login"),

    path(
        "admin/dashboard/",
        admin_dashboard,
        name="admin_dashboard",
    ),

    path(
        "teacher/dashboard/",
        teacher_dashboard,
        name="teacher_dashboard",
    ),

    path(
        "student/dashboard/",
        student_dashboard,
        name="student_dashboard",
    ),

    path(
        "logout/",
        logout_view,
        name="logout",
    ),
]