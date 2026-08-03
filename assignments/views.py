from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from academics.models import SchoolClass, Section, Subject
from assignments.models import Assignment, AssignmentSubmission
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
    
    
    
    
# @login_required
# def assignment_detail(request, pk):

#     assignment = AssignmentService.get_assignment(pk)

#     return render(
#         request,
#         "assignments/assignment_detail.html",
#         {
#             "assignment": assignment,
#         },
#     )
    

@login_required
def assignment_detail(request, pk):

    assignment = AssignmentService.get_assignment(pk)

    statistics = AssignmentService.get_assignment_statistics(
        assignment,
    )

    return render(
        request,
        "assignments/assignment_detail.html",
        {
            "assignment": assignment,
            "statistics": statistics,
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
            "assignments:submission_status",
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
    
    
# @login_required
# def submission_list(request, pk):

#     assignment = AssignmentService.get_assignment(
#         pk,
#     )

#     submissions = AssignmentService.get_submission_list(
#         assignment,
#     )

#     return render(
#         request,
#         "assignments/submission_list.html",
#         {
#             "assignment": assignment,
#             "submissions": submissions,
#         },
#     )        
    
    
    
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
    
    
@login_required
def student_submission_status(request, pk):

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

    if submission is None:

        messages.warning(
            request,
            "You have not submitted this assignment yet.",
        )

        return redirect(
            "assignments:submit",
            pk=pk,
        )

    return render(
        request,
        "assignments/submission_status.html",
        {
            "assignment": assignment,
            "submission": submission,
        },
    )
    
    
    
# @login_required
# def submission_list(request, pk):

#     # assignment = AssignmentService.get_assignment(pk)
    
#     teacher = get_object_or_404(
#     Teacher,
#     user=request.user,
#     )

#     assignment = get_object_or_404(
#         Assignment,
#         pk=pk,
#         teacher=teacher,
#         is_active=True,
#     )

#     submissions = AssignmentService.get_submission_list(
#         assignment,
#     )

#     return render(
#         request,
#         "assignments/submission_list.html",
#         {
#             "assignment": assignment,
#             "submissions": submissions,
#         },
#     )    


@login_required
def submission_list(request, pk):

    print("1. Entered submission_list")

    teacher = get_object_or_404(
        Teacher,
        user=request.user,
    )

    print("2. Teacher:", teacher)

    assignment = get_object_or_404(
        Assignment,
        pk=pk,
        teacher=teacher,
        is_active=True,
    )

    print("3. Assignment:", assignment)

    submissions = AssignmentService.get_submission_list(
        assignment,
    )

    print("4. Query prepared")

    print(list(submissions))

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

    submission = AssignmentService.get_submission_by_id(pk)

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
    
    
@login_required
def assignment_list(request):

    teacher = get_object_or_404(
        Teacher,
        user=request.user,
    )

    assignments = Assignment.objects.filter(
        teacher=teacher,
        is_active=True,
    )

    class_id = request.GET.get("class")
    section_id = request.GET.get("section")
    subject_id = request.GET.get("subject")

    if class_id:
        assignments = assignments.filter(
            school_class_id=class_id,
        )

    if section_id:
        assignments = assignments.filter(
            section_id=section_id,
        )

    if subject_id:
        assignments = assignments.filter(
            subject_id=subject_id,
        )

    context = {
        "assignments": assignments,
        "classes": SchoolClass.objects.all(),
        "sections": Section.objects.all(),
        "subjects": Subject.objects.all(),
    }

    return render(
        request,
        "assignments/assignment_list.html",
        context,
    )
    

@login_required
def teacher_submission_list(request):

    teacher = get_object_or_404(
        Teacher,
        user=request.user,
    )

    submissions = (
        AssignmentService.get_teacher_submissions(
            teacher,
        )
    )

    return render(
        request,
        "assignments/teacher_submission_list.html",
        {
            "submissions": submissions,
        },
    )