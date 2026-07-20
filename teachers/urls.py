from django.urls import path

from . import views

app_name = "teachers"

urlpatterns = [
    path("", views.teacher_list, name="list"),
    path("create/", views.teacher_create, name="create"),
    path("<int:pk>/", views.teacher_detail, name="detail"),
    path("<int:pk>/update/", views.teacher_update, name="update"),
    path("<int:pk>/deactivate/", views.teacher_deactivate, name="deactivate"),


]