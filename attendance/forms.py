from django import forms

from academics.models import SchoolClass, Section
from attendance.models import Attendance


class AttendanceFilterForm(forms.Form):

    date = forms.DateField(
        widget=forms.DateInput(
            attrs={
                "type": "date",
                "class": "form-control",
            }
        )
    )

    session = forms.ChoiceField(
        choices=Attendance.Session.choices,
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )

    school_class = forms.ModelChoiceField(
        queryset=SchoolClass.objects.all(),
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )

    section = forms.ModelChoiceField(
        queryset=Section.objects.all(),
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )
    




class AttendanceUpdateForm(forms.ModelForm):

    class Meta:

        model = Attendance

        fields = [
            "status",
            "remarks",
        ]

        widgets = {
            "status": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
            "remarks": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                }
            ),
        }    



class DailyAttendanceReportForm(forms.Form):

    date = forms.DateField(
        widget=forms.DateInput(
            attrs={
                "type": "date",
                "class": "form-control",
            }
        )
    )

    school_class = forms.ModelChoiceField(
        queryset=SchoolClass.objects.all(),
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )

    section = forms.ModelChoiceField(
        queryset=Section.objects.all(),
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )      
    
    
class AttendanceSearchForm(forms.Form):

    date = forms.DateField(
        required=False,
        widget=forms.DateInput(
            attrs={
                "type": "date",
                "class": "form-control",
            }
        ),
    )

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

    status = forms.ChoiceField(
        required=False,
        choices=[("", "All")] + list(Attendance.Status.choices),
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )

    student = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Student Name",
            }
        ),
    )      
    
    

class MonthlyAttendanceReportForm(forms.Form):

    month = forms.DateField(
        widget=forms.DateInput(
            attrs={
                "type": "month",
                "class": "form-control",
            }
        )
    )

    school_class = forms.ModelChoiceField(
        queryset=SchoolClass.objects.all(),
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )

    section = forms.ModelChoiceField(
        queryset=Section.objects.all(),
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )    