from django import forms

from .models import Student


class StudentCreateForm(forms.ModelForm):
    first_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={"class": "form-control"})
    )

    last_name = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={"class": "form-control"})
    )

    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={"class": "form-control"})
    )

    class Meta:
        model = Student

        fields = [
            "roll_number",
            "school_class",
            "section",
            "father_name",
            "father_mobile",
            "mother_name",
            "mother_mobile",
            "parent_email",
            "dob",
            "gender",
            "blood_group",
            "address",
            "emergency_contact",
            "admission_date",
            "photo",
        ]

        widgets = {
            "roll_number": forms.NumberInput(attrs={"class": "form-control"}),
            "school_class": forms.Select(attrs={"class": "form-select"}),
            "section": forms.Select(attrs={"class": "form-select"}),
            "father_name": forms.TextInput(attrs={"class": "form-control"}),
            "father_mobile": forms.TextInput(attrs={"class": "form-control"}),
            "mother_name": forms.TextInput(attrs={"class": "form-control"}),
            "mother_mobile": forms.TextInput(attrs={"class": "form-control"}),
            "parent_email": forms.EmailInput(attrs={"class": "form-control"}),
            "dob": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "gender": forms.Select(attrs={"class": "form-select"}),
            "blood_group": forms.Select(attrs={"class": "form-select"}),
            "address": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "emergency_contact": forms.TextInput(attrs={"class": "form-control"}),
            "admission_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "photo": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }
        
    def __init__(self, *args, **kwargs):
            user = kwargs.pop("user", None)

            super().__init__(*args, **kwargs)

            if user:
                self.fields["first_name"].initial = user.first_name
                self.fields["last_name"].initial = user.last_name
                self.fields["email"].initial = user.email