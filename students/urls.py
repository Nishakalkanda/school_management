from django.urls import path

from . import views

app_name = "students"

urlpatterns = [
    path("", views.student_list, name="list"),
    path("create/", views.student_create, name="create"),
    path("<int:pk>/",views.student_detail,name="detail",),
    path("<int:pk>/edit/",views.student_update,name="update",),
    path("<int:pk>/deactivate/",views.student_deactivate, name="deactivate",),
    path("student/",views.student_homework_list,name="student_list",),
    path("student/<int:pk>/",views.student_homework_detail, name="student_detail",),
]