from .menu import ADMIN_MENU, TEACHER_MENU, STUDENT_MENU


# def dashboard_menu(request):
#     if not request.user.is_authenticated:
#         return {}

#     role = request.user.role

#     if role == "ADMIN":
#         menu = ADMIN_MENU
#     elif role == "TEACHER":
#         menu = TEACHER_MENU
#     else:
#         menu = STUDENT_MENU

#     return {
#         "sidebar_menu": menu,
#     }



def dashboard_menu(request):

    if not request.user.is_authenticated:
        return {}

    print("ROLE =", request.user.role)

    if request.user.role == "ADMIN":
        menu = ADMIN_MENU

    elif request.user.role == "TEACHER":
        menu = TEACHER_MENU

    else:
        menu = STUDENT_MENU

    return {
        "sidebar_menu": menu,
    }