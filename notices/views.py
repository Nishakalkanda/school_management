from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import NoticeForm
from .services import NoticeService


@login_required
def notice_list(request):

    notices = NoticeService.get_notice_list(
        request.user,
    )
    return render(
        request,
        "notices/notice_list.html",
        {
            "notices": notices,
        },
    )

@login_required
def notice_create(request):

    if request.user.role != "ADMIN":

        messages.error(
            request,
            "You are not authorized to create notices.",
        )

        return redirect("dashboard:home")

    if request.method == "POST":

        form = NoticeForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():

            NoticeService.create_notice(
                request.user,
                form.cleaned_data,
            )

            messages.success(
                request,
                "Notice created successfully.",
            )

            return redirect(
                "notices:list",
            )

    else:

        form = NoticeForm()

    return render(
        request,
        "notices/notice_create.html",
        {
            "form": form,
        },
    )

@login_required
def notice_detail(request, pk):

    notice = NoticeService.get_notice(pk)

    return render(
        request,
        "notices/notice_detail.html",
        {
            "notice": notice,
        },
    )


@login_required
def notice_update(request, pk):
    
    if request.user.role != "ADMIN":

        messages.error(
            request,
            "You are not authorized to update notices.",
        )

        return redirect(
            "dashboard:home",
        )

    notice = NoticeService.get_notice(pk)

    if request.method == "POST":

        form = NoticeForm(
            request.POST,
            request.FILES,
            instance=notice,
        )

        if form.is_valid():

            NoticeService.update_notice(
                notice,
                form.cleaned_data,
            )

            messages.success(
                request,
                "Notice updated successfully.",
            )

            return redirect(
                "notices:list",
            )

    else:

        form = NoticeForm(
            instance=notice,
        )

    return render(
        request,
        "notices/notice_create.html",
        {
            "form": form,
        },
    )


@login_required
def notice_delete(request, pk):
    
    if request.user.role != "ADMIN":

        messages.error(
            request,
            "You are not authorized to delete notices.",
        )

        return redirect(
            "dashboard:home",
        )

    notice = NoticeService.get_notice(pk)

    NoticeService.delete_notice(
        notice,
    )

    messages.success(
        request,
        "Notice deleted successfully.",
    )

    return redirect(
        "notices:list",
    )