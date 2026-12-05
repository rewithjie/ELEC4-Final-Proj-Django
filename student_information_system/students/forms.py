import re

from django import forms

from .models import Student, Teacher

NAME_PATTERN = re.compile(r"^[A-Za-zÀ-ÿñÑ .'-]+$")


def clean_person_name(value):
    value = " ".join(value.split())
    if len(value) < 2:
        raise forms.ValidationError("Please enter a full name.")
    if not NAME_PATTERN.match(value):
        raise forms.ValidationError(
            "Names can only contain letters, spaces, dots, hyphens and apostrophes."
        )
    return value.title()


class PlaceholderFormMixin:
    """On a new (blank) form, show placeholders instead of model default values."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance.pk:
            for name in self.fields:
                self.initial[name] = ""


class StudentForm(PlaceholderFormMixin, forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "mrjr_name",
            "mrjr_age",
            "mrjr_course",
            "mrjr_email",
            "mrjr_year_level",
            "mrjr_student_id",
        ]
        labels = {
            "mrjr_name": "Full name",
            "mrjr_age": "Age",
            "mrjr_course": "Course",
            "mrjr_email": "Email",
            "mrjr_year_level": "Year level",
            "mrjr_student_id": "Student ID",
        }
        widgets = {
            "mrjr_name": forms.TextInput(attrs={"placeholder": "Juan Dela Cruz"}),
            "mrjr_age": forms.NumberInput(attrs={"placeholder": "e.g. 19"}),
            "mrjr_course": forms.TextInput(attrs={"placeholder": "BSIT"}),
            "mrjr_email": forms.EmailInput(attrs={"placeholder": "juan@school.edu"}),
            "mrjr_year_level": forms.NumberInput(attrs={"placeholder": "1 to 5"}),
            "mrjr_student_id": forms.TextInput(attrs={"placeholder": "23-SC-0001"}),
        }

    def clean_mrjr_name(self):
        return clean_person_name(self.cleaned_data["mrjr_name"])

    def clean_mrjr_course(self):
        return self.cleaned_data["mrjr_course"].strip().upper()

    def clean_mrjr_email(self):
        return self.cleaned_data["mrjr_email"].strip().lower()

    def clean_mrjr_student_id(self):
        return self.cleaned_data["mrjr_student_id"].strip().upper()


class TeacherForm(PlaceholderFormMixin, forms.ModelForm):
    class Meta:
        model = Teacher
        fields = [
            "mrjr_name",
            "mrjr_age",
            "mrjr_email",
            "mrjr_department",
            "mrjr_subject",
            "mrjr_years_experience",
            "mrjr_teacher_id",
        ]
        labels = {
            "mrjr_name": "Full name",
            "mrjr_age": "Age",
            "mrjr_email": "Email",
            "mrjr_department": "Department",
            "mrjr_subject": "Subject handled",
            "mrjr_years_experience": "Years of experience",
            "mrjr_teacher_id": "Teacher ID",
        }
        widgets = {
            "mrjr_name": forms.TextInput(attrs={"placeholder": "Maria Santos"}),
            "mrjr_age": forms.NumberInput(attrs={"placeholder": "e.g. 35"}),
            "mrjr_years_experience": forms.NumberInput(attrs={"placeholder": "e.g. 10"}),
            "mrjr_email": forms.EmailInput(attrs={"placeholder": "maria@school.edu"}),
            "mrjr_department": forms.TextInput(
                attrs={"placeholder": "College of Computing"}
            ),
            "mrjr_subject": forms.TextInput(attrs={"placeholder": "Web Development"}),
            "mrjr_teacher_id": forms.TextInput(attrs={"placeholder": "T-0001"}),
        }

    def clean_mrjr_name(self):
        return clean_person_name(self.cleaned_data["mrjr_name"])

    def clean_mrjr_email(self):
        return self.cleaned_data["mrjr_email"].strip().lower()

    def clean_mrjr_teacher_id(self):
        return self.cleaned_data["mrjr_teacher_id"].strip().upper()


class AdminLoginForm(forms.Form):
    email = forms.CharField(
        label="Admin email",
        max_length=150,
        widget=forms.TextInput(
            attrs={
                "placeholder": "mrjr@admin",
                "autocomplete": "username",
                "autofocus": True,
            }
        ),
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(
            attrs={
                "placeholder": "Enter your password",
                "autocomplete": "current-password",
            }
        ),
    )
