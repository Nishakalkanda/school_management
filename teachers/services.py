from django.contrib.auth import get_user_model
from django.db import transaction

from core.utils import generate_code
from accounts.services import UserService

from .models import Teacher

User = get_user_model()


class TeacherService:

    @staticmethod
    @transaction.atomic
    def create_teacher(data):

        employee_id = generate_code(
            "EMP",
            Teacher,
            "employee_id",
        )


        user = UserService.create_user(
            username=employee_id,
            role="TEACHER",
            first_name=data["first_name"],
            last_name=data["last_name"],
            email=data["email"],
        )
        teacher = Teacher.objects.create(
            user=user,
            employee_id=employee_id,
            subject=data["subject"],
            qualification=data["qualification"],
            experience=data["experience"],
            joining_date=data["joining_date"],
            phone=data["phone"],
            gender=data["gender"],
            address=data["address"],
            photo=data.get("photo"),
        )
        
        
    @staticmethod
    @transaction.atomic
    def update_teacher(teacher, data):

        user = teacher.user

        user.first_name = data["first_name"]
        user.last_name = data["last_name"]
        user.email = data["email"]
        user.save()

        teacher.subject = data["subject"]
        teacher.qualification = data["qualification"]
        teacher.experience = data["experience"]
        teacher.joining_date = data["joining_date"]
        teacher.phone = data["phone"]
        teacher.gender = data["gender"]
        teacher.address = data["address"]

        if data.get("photo"):
            teacher.photo = data["photo"]

        teacher.save()
        
        
    @staticmethod
    @transaction.atomic
    def deactivate_teacher(teacher):

        teacher.is_active = False
        teacher.save(update_fields=["is_active"])

        teacher.user.is_active = False
        teacher.user.save(update_fields=["is_active"])    

        return teacher

