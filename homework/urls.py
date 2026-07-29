from django.urls import path

from students.views import student_homework_detail, student_homework_list
from . import views

app_name = "homework"

urlpatterns = [
    path("", views.homework_list, name="list"),
    path("create/", views.homework_create, name="create"),
    path("<int:pk>/", views.homework_detail, name="detail"),
    path("<int:pk>/update/", views.homework_update, name="update"),
    path("<int:pk>/delete/", views.homework_delete, name="delete"),

    # Student
    path("student/", student_homework_list, name="student_list"),
    path("student/<int:pk>/", student_homework_detail, name="student_detail"),
]