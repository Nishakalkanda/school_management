from django.contrib.auth import authenticate, login
from django.shortcuts import redirect, render
from django.contrib.auth import logout
from .forms import LoginForm
from django.contrib.auth.decorators import login_required



def logout_view(request):
    logout(request)
    return redirect("login")



def login_view(request):

    if request.user.is_authenticated:

        if request.user.role == "ADMIN":
            return redirect("dashboard:admin")

        elif request.user.role == "TEACHER":
            return redirect("dashboard:teacher")

        elif request.user.role == "STUDENT":
            return redirect("dashboard:student")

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

                return redirect("dashboard:home")

            form.add_error(
                None,
                "Invalid username or password.",
            )

    return render(
        request,
        "registration/login.html",
        {"form": form},
    )