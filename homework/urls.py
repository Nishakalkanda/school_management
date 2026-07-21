from django.urls import path

from . import views

app_name = "homework"

urlpatterns = [

    path(
        "",
        views.homework_list,
        name="list",
    ),

    path(
        "create/",
        views.homework_create,
        name="create",
    ),

    path(
        "<int:pk>/",
        views.homework_detail,
        name="detail",
    ),

    path(
        "<int:pk>/update/",
        views.homework_update,
        name="update",
    ),

    path(
        "<int:pk>/delete/",
        views.homework_delete,
        name="delete",
    ),
]