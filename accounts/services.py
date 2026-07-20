from django.contrib.auth import get_user_model

User = get_user_model()


class UserService:

    @staticmethod
    def create_user(
        *,
        username,
        role,
        first_name,
        last_name="",
        email="",
        password="Welcome@123",
    ):

        return User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            email=email,
            role=role,
        )