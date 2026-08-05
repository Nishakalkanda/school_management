from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render, redirect



# @login_required
# def dashboard(request):

#     if request.user.is_authenticated:
#         return redirect("dashboard:home")

@login_required
def admin_dashboard(request):
    return render(request, "dashboard/admin_dashboard.html")


from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from teachers.models import Teacher
from dashboard.services import DashboardService


@login_required
def teacher_dashboard(request):
    
    print("Logged in ID:", request.user.id)
    print("Logged in Username:", request.user.username)
    print("Logged in Role:", request.user.role)

    teacher = get_object_or_404(
        Teacher,
        user=request.user,
    )
    context = DashboardService.get_teacher_dashboard(
        teacher,
    )

    return render(
        request,
        "dashboard/teacher_dashboard.html",
        context,
    )

@login_required
def student_dashboard(request):
    return render(request, "dashboard/student_dashboard.html")


@login_required
def dashboard(request):

    if request.user.role == "ADMIN":
        return redirect("dashboard:admin")

    elif request.user.role == "TEACHER":
        return redirect("dashboard:teacher")

    elif request.user.role == "STUDENT":
        return redirect("dashboard:student")

    return redirect("login")