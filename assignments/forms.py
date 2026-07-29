from django import forms

from .models import (
    Assignment,
    AssignmentSubmission,
)


class AssignmentForm(forms.ModelForm):

    class Meta:

        model = Assignment

        exclude = [
            "teacher",
            "created_at",
            "updated_at",
            "is_active",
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

            "total_marks": forms.NumberInput(
                attrs={
                    "class": "form-control",
                }
            ),

            "assigned_date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control",
                }
            ),

            "due_date": forms.DateInput(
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

        assigned_date = cleaned_data.get("assigned_date")
        due_date = cleaned_data.get("due_date")

        if (
            assigned_date
            and due_date
            and due_date < assigned_date
        ):

            raise forms.ValidationError(
                "Due date cannot be before assigned date."
            )

        return cleaned_data
    
    
    

class AssignmentSubmissionForm(forms.ModelForm):

    class Meta:

        model = AssignmentSubmission

        fields = [
            "answer_text",
            "solution",
        ]

        widgets = {

            "answer_text": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 10,
                    "placeholder": "Write your answer here...",
                }
            ),

            "solution": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                }
            ),
        }

    def clean(self):

        cleaned_data = super().clean()

        answer = cleaned_data.get("answer_text")

        solution = cleaned_data.get("solution")

        if not answer and not solution:

            raise forms.ValidationError(
                "Please write an answer or upload a file."
            )

        return cleaned_data
        
        
        
class SubmissionReviewForm(forms.ModelForm):

    class Meta:

        model = AssignmentSubmission

        fields = [

            "marks_obtained",

            "remarks",

            "status",

        ]

        widgets = {

            "marks_obtained": forms.NumberInput(
                attrs={
                    "class": "form-control",
                }
            ),

            "remarks": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                }
            ),

            "status": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
        }
        
        
        def clean_marks_obtained(self):

            marks = self.cleaned_data["marks_obtained"]

            assignment = self.instance.assignment

            if marks > assignment.total_marks:

                raise forms.ValidationError(
                    f"Marks cannot exceed {assignment.total_marks}."
                )

            return marks            