from django.urls import path

from . import views

app_name = "assignments"

urlpatterns = [
    # Teacher Assignment
    path(
        "",
        views.assignment_list,
        name="list",
    ),
    path(
        "create/",
        views.assignment_create,
        name="create",
    ),
    path(
        "<int:pk>/",
        views.assignment_detail,
        name="detail",
    ),
    path(
        "<int:pk>/update/",
        views.assignment_update,
        name="update",
    ),
    path(
        "<int:pk>/delete/",
        views.assignment_delete,
        name="delete",
    ),

    # Student Assignment
    path(
        "student/",
        views.student_assignment_list,
        name="student_list",
    ),
    path(
        "student/<int:pk>/",
        views.student_assignment_detail,
        name="student_detail",
    ),
    path(
        "student/<int:pk>/submit/",
        views.submit_assignment,
        name="submit",
    ),
    path(
        "student/<int:pk>/status/",
        views.student_submission_status,
        name="submission_status",
    ),

    # Teacher Review
    path(
        "<int:pk>/submissions/",
        views.submission_list,
        name="submission_list",
    ),
    path(
        "submission/<int:pk>/review/",
        views.review_submission,
        name="review_submission",
    ),
    
    path(
    "teacher/submissions/",
    views.teacher_submission_list,
    name="teacher_submissions",
),
]