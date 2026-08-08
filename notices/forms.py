from django import forms

from .models import Notice


class NoticeForm(forms.ModelForm):

    class Meta:

        model = Notice

        fields = [
            "title",
            "description",
            "notice_for",
            "start_date",
            "end_date",
            "attachment",
        ]

        widgets = {

            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                }
            ),

            "notice_for": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "start_date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control",
                }
            ),

            "end_date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control",
                }
            ),

            "attachment": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                }
            ),
            }
        
        
        def clean(self):

            cleaned_data = super().clean()

            start_date = cleaned_data.get("start_date")

            end_date = cleaned_data.get("end_date")

            if (
                start_date
                and end_date
                and start_date > end_date
            ):

                raise forms.ValidationError(
                    "End Date must be greater than Start Date."
                )

            return cleaned_data   