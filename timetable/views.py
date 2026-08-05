from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from students.models import Student
from .forms import TimeSlotForm, TimetableFilterForm, TimetableForm
from .services import TimeSlotService, TimetableService
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render
from teachers.models import Teacher
from .models import Timetable



@login_required
def time_slot_list(request):

    slots = TimeSlotService.get_time_slots()

    return render(
        request,
        "timetable/time_slot_list.html",
        {
            "slots": slots,
        },
    )
    
    
@login_required
def time_slot_create(request):

    if request.method == "POST":

        form = TimeSlotForm(request.POST)

        if form.is_valid():

            TimeSlotService.create_time_slot(
                form.cleaned_data,
            )

            messages.success(
                request,
                "Time slot created successfully.",
            )

            return redirect(
                "timetable:time_slot_list",
            )

    else:

        form = TimeSlotForm()

    return render(
        request,
        "timetable/time_slot_create.html",
        {
            "form": form,
        },
    )
    

@login_required
def time_slot_update(request, pk):

    slot = TimeSlotService.get_time_slot(pk)

    if request.method == "POST":

        form = TimeSlotForm(
            request.POST,
            instance=slot,
        )

        if form.is_valid():

            TimeSlotService.update_time_slot(
                slot,
                form.cleaned_data,
            )

            messages.success(
                request,
                "Time slot updated successfully.",
            )

            return redirect(
                "timetable:time_slot_list",
            )

    else:

        form = TimeSlotForm(
            instance=slot,
        )

    return render(
        request,
        "timetable/time_slot_create.html",
        {
            "form": form,
        },
    )
    
@login_required
def time_slot_delete(request, pk):

    slot = TimeSlotService.get_time_slot(pk)

    TimeSlotService.delete_time_slot(slot)

    messages.success(
        request,
        "Time slot deleted successfully.",
    )

    return redirect(
        "timetable:time_slot_list",
    )            
    

@login_required
def teacher_timetable(request):

    teacher = get_object_or_404(
        Teacher,
        user=request.user,
    )

    timetable = Timetable.objects.filter(
        teacher=teacher,
        is_active=True,
    ).select_related(
        "school_class",
        "section",
        "subject",
        "time_slot",
    ).order_by(
        "day",
        "time_slot__start_time",
    )

    return render(
        request,
        "timetable/teacher_timetable.html",
        {
            "timetable": timetable,
        },
    )    
    
    
@login_required
def timetable_list(request):

    timetable = TimetableService.get_timetable()

    return render(
        request,
        "timetable/timetable_list.html",
        {
            "timetable": timetable,
        },
    )        
    
    
@login_required
def timetable_create(request):

    if request.method == "POST":

        form = TimetableForm(
            request.POST,
        )

        if form.is_valid():

            TimetableService.create_timetable(
                form.cleaned_data,
            )

            messages.success(
                request,
                "Timetable created successfully.",
            )

            return redirect(
                "timetable:list",
            )

    else:

        form = TimetableForm()

    return render(
        request,
        "timetable/timetable_create.html",
        {
            "form": form,
        },
    )
    


@login_required
def timetable_update(request, pk):

    timetable = TimetableService.get_timetable_by_id(pk)

    if request.method == "POST":

        form = TimetableForm(
            request.POST,
            instance=timetable,
        )

        if form.is_valid():

            TimetableService.update_timetable(
                timetable,
                form.cleaned_data,
            )

            messages.success(
                request,
                "Timetable updated successfully.",
            )

            return redirect(
                "timetable:list",
            )

    else:

        form = TimetableForm(
            instance=timetable,
        )

    return render(
        request,
        "timetable/timetable_create.html",
        {
            "form": form,
        },
    )
    
    
@login_required
def timetable_delete(request, pk):

    timetable = TimetableService.get_timetable_by_id(pk)

    TimetableService.delete_timetable(
        timetable,
    )

    messages.success(
        request,
        "Timetable deleted successfully.",
    )

    return redirect(
        "timetable:list",
    )            
    
    
@login_required
def timetable_list(request):

    form = TimetableFilterForm(
        request.GET or None,
    )

    filters = {}

    school_class = None
    section = None

    if form.is_valid():

        filters = form.cleaned_data

        school_class = filters.get("school_class")
        section = filters.get("section")

    timetable, days = TimetableService.get_weekly_timetable(
    school_class,
    section,
)
    return render(
    request,
    "timetable/timetable_list.html",
    {
        "form": form,
        "timetable": timetable,
        "days": days,
    },
)
    
    
    

@login_required
def student_timetable(request):

    student = get_object_or_404(
        Student,
        user=request.user,
    )

    timetable = TimetableService.get_student_timetable(
        student,
    )

    return render(
        request,
        "timetable/student_timetable.html",
        {
            "timetable": timetable,
        },
    )    