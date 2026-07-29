from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.core.paginator import Paginator
from django.db.models import Q

from teachers.models import Teacher

from .forms import HomeworkForm
from .models import Homework
from .services import HomeworkService


@login_required
def homework_list(request):

    search = request.GET.get("search", "")

    homeworks = HomeworkService.get_homework_list()

    if search:

        homeworks = homeworks.filter(
            Q(title__icontains=search)
            | Q(subject__name__icontains=search)
            | Q(school_class__name__icontains=search)
            | Q(section__name__icontains=search)
        )

    paginator = Paginator(homeworks, 10)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "homework/homework_list.html",
        {
            "page_obj": page_obj,
            "search": search,
        },
    )
    
    

@login_required
def homework_create(request):

    if request.method == "POST":

        form = HomeworkForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():

            teacher = get_object_or_404(
                Teacher,
                user=request.user,
            )

            data = form.cleaned_data

            HomeworkService.create_homework(
                teacher,
                data,
            )

            messages.success(
                request,
                "Homework created successfully.",
            )

            return redirect("homework:list")

    else:

        form = HomeworkForm()

    return render(
        request,
        "homework/homework_create.html",
        {
            "form": form,
        },
    )
    
@login_required
def homework_detail(request, pk):

    homework = HomeworkService.get_homework(pk)

    return render(
        request,
        "homework/homework_detail.html",
        {
            "homework": homework,
        },
    )    
    
    
    

@login_required
def homework_update(request, pk):

    homework = HomeworkService.get_homework(pk)

    if request.method == "POST":

        form = HomeworkForm(
            request.POST,
            request.FILES,
            instance=homework,
        )

        if form.is_valid():

            HomeworkService.update_homework(
                homework,
                form.cleaned_data,
            )

            messages.success(
                request,
                "Homework updated successfully.",
            )

            return redirect("homework:list")

    else:

        form = HomeworkForm(
            instance=homework,
        )

    return render(
        request,
        "homework/homework_create.html",
        {
            "form": form,
        },
    )
    
    

@login_required
def homework_delete(request, pk):

    homework = get_object_or_404(
        Homework,
        pk=pk,
        is_active=True,
    )

    HomeworkService.delete_homework(
        homework,
    )

    messages.success(
        request,
        "Homework deleted successfully.",
    )

    return redirect("homework:list")        