from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from assignments.service import AssignmentService
from teachers.models import Teacher
from students.models import Student

from .forms import (
    AssignmentForm,
    AssignmentSubmissionForm,
    SubmissionReviewForm,
)

from django.shortcuts import get_object_or_404


 

@login_required
def assignment_list(request):

    assignments = AssignmentService.get_assignment_list()

    return render(
        request,
        "assignments/assignment_list.html",
        {
            "assignments": assignments,
        },
    )    
    
    
    
@login_required
def assignment_create(request):

    if request.method == "POST":

        form = AssignmentForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():
            print("Logged in user:", request.user)
            print("User ID:", request.user.id)
            print("Authenticated:", request.user.is_authenticated)

            teacher = get_object_or_404(
                Teacher,
                user=request.user,
            )

            AssignmentService.create_assignment(
                teacher,
                form.cleaned_data,
            )

            messages.success(
                request,
                "Assignment created successfully.",
            )

            return redirect(
                "assignments:list",
            )

    else:

        form = AssignmentForm()

    return render(
        request,
        "assignments/assignment_create.html",
        {
            "form": form,
        },
    )    
    
    
    
    
@login_required
def assignment_detail(request, pk):

    assignment = AssignmentService.get_assignment(pk)

    return render(
        request,
        "assignments/assignment_detail.html",
        {
            "assignment": assignment,
        },
    )
    
    
@login_required
def assignment_update(request, pk):

    assignment = AssignmentService.get_assignment(pk)

    if request.method == "POST":

        form = AssignmentForm(
            request.POST,
            request.FILES,
            instance=assignment,
        )

        if form.is_valid():

            AssignmentService.update_assignment(
                assignment,
                form.cleaned_data,
            )

            messages.success(
                request,
                "Assignment updated successfully.",
            )

            return redirect(
                "assignments:list",
            )

    else:

        form = AssignmentForm(
            instance=assignment,
        )

    return render(
        request,
        "assignments/assignment_create.html",
        {
            "form": form,
        },
    )
    
    
    
@login_required
def assignment_delete(request, pk):

    assignment = AssignmentService.get_assignment(pk)

    AssignmentService.delete_assignment(
        assignment,
    )

    messages.success(
        request,
        "Assignment deleted successfully.",
    )

    return redirect(
        "assignments:list",
    )
    
    

@login_required
def student_assignment_list(request):

    student = get_object_or_404(
    Student,
    user=request.user,
)

    assignments = AssignmentService.get_student_assignments(
        student,
    )

    return render(
        request,
        "assignments/student_assignment_list.html",
        {
            "assignments": assignments,
        },
    )                
    
    
    
@login_required
def student_assignment_detail(request, pk):

    student = get_object_or_404(
    Student,
    user=request.user,
)

    assignment = AssignmentService.get_student_assignment(
        student,
        pk,
    )

    submission = AssignmentService.get_submission(
        assignment,
        student,
    )

    return render(
        request,
        "assignments/student_assignment_detail.html",
        {
            "assignment": assignment,
            "submission": submission,
        },
    )    
    
    
@login_required
def submit_assignment(request, pk):

    student = get_object_or_404(
    Student,
    user=request.user,
)


    assignment = AssignmentService.get_student_assignment(
        student,
        pk,
    )

    if request.method == "POST":

        form = AssignmentSubmissionForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():

            AssignmentService.submit_assignment(
                assignment,
                student,
                request.FILES.get("solution"),
                form.cleaned_data["answer_text"],
            )

            messages.success(
                request,
                "Assignment submitted successfully.",
            )

            return redirect(
                "assignments:student_detail",
                pk=pk,
            )

    else:

        form = AssignmentSubmissionForm()

    return render(
        request,
        "assignments/submission_create.html",
        {
            "form": form,
            "assignment": assignment,
        },
    )
    
    
@login_required
def submission_list(request, pk):

    assignment = AssignmentService.get_assignment(
        pk,
    )

    submissions = AssignmentService.get_submission_list(
        assignment,
    )

    return render(
        request,
        "assignments/submission_list.html",
        {
            "assignment": assignment,
            "submissions": submissions,
        },
    )        
    
    
    
@login_required
def review_submission(request, pk):

    submission = AssignmentService.get_submission_by_id(
        pk,
    )

    if request.method == "POST":

        form = SubmissionReviewForm(
            request.POST,
            instance=submission,
        )

        if form.is_valid():

            AssignmentService.review_submission(
                submission,
                form.cleaned_data,
            )

            messages.success(
                request,
                "Submission reviewed successfully.",
            )

            return redirect(
                "assignments:submission_list",
                submission.assignment.id,
            )

    else:

        form = SubmissionReviewForm(
            instance=submission,
        )

    return render(
        request,
        "assignments/submission_review.html",
        {
            "form": form,
            "submission": submission,
        },
    )    