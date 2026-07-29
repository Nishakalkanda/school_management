from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.shortcuts import get_object_or_404

from assignments.forms import AssignmentForm, AssignmentSubmissionForm, SubmissionReviewForm
from assignments.service import AssignmentService
from students.models import Student

from .forms import TeacherCreateForm, TeacherUpdateForm
from .models import Teacher
from .services import TeacherService
from django.core.paginator import Paginator
from django.db.models import Q

@login_required
def teacher_list(request):

    search = request.GET.get("search", "")

    teachers = Teacher.objects.filter(
        is_active=True
    ).select_related(
        "user",
        "subject",
    )

    if search:

        teachers = teachers.filter(

            Q(employee_id__icontains=search) |
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search) |
            Q(subject__name__icontains=search)

        )

    teachers = teachers.order_by("employee_id")

    paginator = Paginator(
        teachers,
        5
    )

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "teachers/teacher_list.html",
        {
            "page_obj": page_obj,
            "search": search,
        },
    )

@login_required
def teacher_create(request):

    if request.method == "POST":

        form = TeacherCreateForm(request.POST)

        if form.is_valid():

            TeacherService.create_teacher(
                form.cleaned_data
            )

            messages.success(
                request,
                "Teacher created successfully.",
            )

            return redirect("teachers:list")

    else:

        form = TeacherCreateForm()

    return render(
        request,
        "teachers/teacher_create.html",
        {
            "form": form,
        },
    )
    


@login_required
def teacher_detail(request, pk):

    teacher = get_object_or_404(
        Teacher.objects.select_related(
            "user",
            "subject",
        ),
        pk=pk,
        is_active=True,
    )

    return render(
        request,
        "teachers/teacher_detail.html",
        {
            "teacher": teacher,
        },
    )
    
    
    


@login_required
def teacher_update(request, pk):

    teacher = get_object_or_404(
        Teacher,
        pk=pk,
        is_active=True,
    )

    if request.method == "POST":

        form = TeacherUpdateForm(
            request.POST,
            request.FILES,
            instance=teacher,
        )

        if form.is_valid():

            TeacherService.update_teacher(
                teacher,
                form.cleaned_data,
            )

            messages.success(
                request,
                "Teacher updated successfully."
            )

            return redirect(
                "teachers:detail",
                pk=teacher.pk,
            )

    else:

        form = TeacherUpdateForm(
            instance=teacher,
        )

    return render(
        request,
        "teachers/teacher_update.html",
        {
            "form": form,
            "teacher": teacher,
        },
    )   
    
    

@login_required
def teacher_deactivate(request, pk):

    teacher = get_object_or_404(
        Teacher,
        pk=pk,
        is_active=True,
    )

    if request.method == "POST":

        TeacherService.deactivate_teacher(teacher)

        messages.success(
            request,
            "Teacher deactivated successfully."
        )

        return redirect("teachers:list")

    return render(
        request,
        "teachers/teacher_confirm_delete.html",
        {
            "teacher": teacher,
        },
    )     
    
   