from django.urls import path

from . import views

app_name = "timetable"

urlpatterns = [

    path(
        "time-slots/",
        views.time_slot_list,
        name="time_slot_list",
    ),

    path(
        "time-slots/create/",
        views.time_slot_create,
        name="time_slot_create",
    ),

    path(
        "time-slots/<int:pk>/update/",
        views.time_slot_update,
        name="time_slot_update",
    ),

    path(
        "time-slots/<int:pk>/delete/",
        views.time_slot_delete,
        name="time_slot_delete",
    ),
    
    path(
        "",
        views.timetable_list,
        name="list",
    ),

    path(
        "create/",
        views.timetable_create,
        name="create",
    ),

    path(
        "<int:pk>/update/",
        views.timetable_update,
        name="update",
    ),

    path(
        "<int:pk>/delete/",
        views.timetable_delete,
        name="delete",
    ),
    
   path(
        "student/",
        views.student_timetable,
        name="student_timetable",
    ),

    
    path(
    "teacher/",
    views.teacher_timetable,
    name="teacher_timetable",
),

]