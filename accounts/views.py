from django.contrib.auth import authenticate, login
from django.shortcuts import redirect, render
from django.contrib.auth import logout
from .forms import LoginForm
from django.contrib.auth.decorators import login_required


@login_required
def dashboard(request):

    if request.user.role == "ADMIN":
        return redirect("admin_dashboard")

    elif request.user.role == "TEACHER":
        return redirect("teacher_dashboard")

    elif request.user.role == "STUDENT":
        return redirect("student_dashboard")




@login_required
def admin_dashboard(request):
    return render(request, "dashboard/admin_dashboard.html")


@login_required
def teacher_dashboard(request):
    return render(request, "dashboard/teacher_dashboard.html")


@login_required
def student_dashboard(request):
    return render(request, "dashboard/student_dashboard.html")




def logout_view(request):
    logout(request)
    return redirect("login")



def login_view(request):

    if request.user.is_authenticated:

        if request.user.role == "ADMIN":
            return redirect("admin_dashboard")

        elif request.user.role == "TEACHER":
            return redirect("teacher_dashboard")

        elif request.user.role == "STUDENT":
            return redirect("student_dashboard")

    form = LoginForm()

    if request.method == "POST":

        form = LoginForm(request.POST)

        if form.is_valid():

            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            user = authenticate(
                request,
                username=username,
                password=password,
            )

            if user is not None:

                login(request, user)

                return redirect("dashboard")

            form.add_error(
                None,
                "Invalid username or password.",
            )

    return render(
        request,
        "registration/login.html",
        {"form": form},
    )