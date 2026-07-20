from django.contrib.auth import get_user_model
from django.db import transaction
from accounts.services import UserService
from .models import Student
from core.utils import generate_code

User = get_user_model()


class StudentService:

    @staticmethod
    @transaction.atomic
    def create_student(data):

        admission_number = generate_code("ADM", Student, "admission_number")

        username = admission_number


        user = UserService.create_user(
            username=admission_number,
            role="STUDENT",
            first_name=data["first_name"],
            last_name=data["last_name"],
            email=data["email"],
        )
        student = Student.objects.create(
            user=user,
            admission_number=admission_number,
            roll_number=data["roll_number"],
            school_class=data["school_class"],
            section=data["section"],
            father_name=data["father_name"],
            father_mobile=data["father_mobile"],
            mother_name=data["mother_name"],
            mother_mobile=data["mother_mobile"],
            parent_email=data["parent_email"],
            dob=data["dob"],
            gender=data["gender"],
            blood_group=data["blood_group"],
            address=data["address"],
            emergency_contact=data["emergency_contact"],
            admission_date=data["admission_date"],
            photo=data.get("photo"),
        )
        return student
 

@staticmethod
@transaction.atomic
def update_student(student, data):

    user = student.user

    user.first_name = data["first_name"]
    user.last_name = data["last_name"]
    user.email = data["email"]
    user.save()

    student.roll_number = data["roll_number"]
    student.school_class = data["school_class"]
    student.section = data["section"]
    student.father_name = data["father_name"]
    student.father_mobile = data["father_mobile"]
    student.mother_name = data["mother_name"]
    student.mother_mobile = data["mother_mobile"]
    student.parent_email = data["parent_email"]
    student.dob = data["dob"]
    student.gender = data["gender"]
    student.blood_group = data["blood_group"]
    student.address = data["address"]
    student.emergency_contact = data["emergency_contact"]
    student.admission_date = data["admission_date"]

    if data.get("photo"):
        student.photo = data["photo"]

    student.save()

    return student    

@staticmethod
@transaction.atomic
def deactivate_student(student):

    student.is_active = False
    student.save(update_fields=["is_active"])

    user = student.user
    user.is_active = False
    user.save(update_fields=["is_active"])