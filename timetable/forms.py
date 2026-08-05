from django import forms

from academics.models import SchoolClass, Section
from teachers.models import TeacherAssignment

from .models import (
    TimeSlot,
    Timetable,
)


class TimeSlotForm(forms.ModelForm):

    class Meta:

        model = TimeSlot

        fields = "__all__"

        widgets = {

            "period_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                }
            ),

            "start_time": forms.TimeInput(
                attrs={
                    "type": "time",
                    "class": "form-control",
                }
            ),

            "end_time": forms.TimeInput(
                attrs={
                    "type": "time",
                    "class": "form-control",
                }
            ),

        }

    # def clean(self):

    #     cleaned_data = super().clean()

    #     start = cleaned_data.get("start_time")

    #     end = cleaned_data.get("end_time")

    #     if start and end and end <= start:

    #         raise forms.ValidationError(
    #             "End time must be greater than start time."
    #         )

    #     return cleaned_data
    
    def clean(self):

        cleaned_data = super().clean()

        teacher = cleaned_data.get("teacher")
        school_class = cleaned_data.get("school_class")
        section = cleaned_data.get("section")
        subject = cleaned_data.get("subject")

        exists = TeacherAssignment.objects.filter(
            teacher=teacher,
            school_class=school_class,
            section=section,
            subject=subject,
            is_active=True,
        ).exists()

        if not exists:

            raise forms.ValidationError(
                "Selected teacher is not assigned to this class, section and subject."
            )

        return cleaned_data
    
    
class TimetableForm(forms.ModelForm):

    class Meta:

        model = Timetable

        exclude = [
            "created_at",
            "updated_at",
            "is_active",
        ]

        widgets = {

            "teacher": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "school_class": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "section": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "subject": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "day": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "time_slot": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "room_number": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Room Number",
                }
            ),
        }    
        
        
       
class TimetableFilterForm(forms.Form):

    school_class = forms.ModelChoiceField(
        queryset=SchoolClass.objects.all(),
        required=False,
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )

    section = forms.ModelChoiceField(
        queryset=Section.objects.all(),
        required=False,
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )

    day = forms.ChoiceField(
        choices=[("", "All Days")] + list(Timetable.WeekDay.choices),
        required=False,
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )        