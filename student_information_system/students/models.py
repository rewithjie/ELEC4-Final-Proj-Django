from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.db import models

student_id_validator = RegexValidator(
    regex=r"^\d{2}-[A-Z]{2}-\d{4}$",
    message="Student ID must look like 23-SC-0001.",
)

teacher_id_validator = RegexValidator(
    regex=r"^T-\d{4}$",
    message="Teacher ID must look like T-0001.",
)


class Student(models.Model):
    mrjr_name = models.CharField(max_length=100)
    mrjr_age = models.IntegerField(
        validators=[
            MinValueValidator(15, "A college student must be at least 15 years old."),
            MaxValueValidator(100, "Age cannot be more than 100."),
        ]
    )
    mrjr_course = models.CharField(max_length=100)
    mrjr_email = models.EmailField(default="example@email.com")
    mrjr_year_level = models.IntegerField(
        default=1,
        validators=[
            MinValueValidator(1, "Year level starts at 1."),
            MaxValueValidator(5, "Year level cannot be higher than 5."),
        ],
    )
    mrjr_student_id = models.CharField(
        default="22-SC-0000",
        max_length=20,
        unique=True,
        validators=[student_id_validator],
    )

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.mrjr_student_id} — {self.mrjr_name}"


class Teacher(models.Model):
    mrjr_teacher_id = models.CharField(
        max_length=20,
        unique=True,
        validators=[teacher_id_validator],
    )
    mrjr_name = models.CharField(max_length=100)
    mrjr_email = models.EmailField(unique=True)
    mrjr_department = models.CharField(max_length=100)
    mrjr_subject = models.CharField(max_length=100)
    mrjr_age = models.IntegerField(
        validators=[
            MinValueValidator(21, "A teacher must be at least 21 years old."),
            MaxValueValidator(100, "Age cannot be more than 100."),
        ]
    )
    mrjr_years_experience = models.IntegerField(
        default=0,
        validators=[
            MinValueValidator(0, "Years of experience cannot be negative."),
            MaxValueValidator(80, "Years of experience looks too high."),
        ],
    )

    class Meta:
        ordering = ["id"]

    def clean(self):
        super().clean()
        if (
            self.mrjr_age is not None
            and self.mrjr_years_experience is not None
            and self.mrjr_years_experience > self.mrjr_age - 18
        ):
            raise ValidationError(
                {
                    "mrjr_years_experience": (
                        "Experience can't be more than the teacher's age minus 18."
                    )
                }
            )

    def __str__(self):
        return f"{self.mrjr_teacher_id} — {self.mrjr_name}"
