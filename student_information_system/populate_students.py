import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_information_system.settings')
django.setup()

from django.db import connection
from students.models import Student

mrjr_students_data = [
    {"mrjr_name": "Nics Quinto", "mrjr_age": 20, "mrjr_course": "BSCS", "mrjr_email": "nics.quinto@email.com"},
    {"mrjr_name": "Mark Rosario", "mrjr_age": 21, "mrjr_course": "BSIT", "mrjr_email": "mark.rosario@email.com"},
    {"mrjr_name": "Elisa Rosario", "mrjr_age": 19, "mrjr_course": "BSIS", "mrjr_email": "elisa.rosario@email.com"},
    {"mrjr_name": "Jie Quinto", "mrjr_age": 22, "mrjr_course": "BSIT", "mrjr_email": "jie.quinto@email.com"},
    {"mrjr_name": "Maria Rosario", "mrjr_age": 20, "mrjr_course": "BSCS", "mrjr_email": "maria.rosario@email.com"},
    {"mrjr_name": "Kram Rosario", "mrjr_age": 21, "mrjr_course": "BSIS", "mrjr_email": "kram.rosario@email.com"},
    {"mrjr_name": "Elise Quinto", "mrjr_age": 19, "mrjr_course": "BSIT", "mrjr_email": "elise.quinto@email.com"},
    {"mrjr_name": "Rejie Rosario", "mrjr_age": 22, "mrjr_course": "BSCS", "mrjr_email": "rejie.rosario@email.com"},
    {"mrjr_name": "Ria Quinto", "mrjr_age": 20, "mrjr_course": "BSIS", "mrjr_email": "ria.quinto@email.com"},
    {"mrjr_name": "Marya Quinto", "mrjr_age": 19, "mrjr_course": "BSIT", "mrjr_email": "marya.quinto@email.com"},
]

with connection.cursor() as mrjr_cursor:
    mrjr_cursor.execute("TRUNCATE TABLE students_student RESTART IDENTITY;")

for mrjr_data in mrjr_students_data:
    Student.objects.create(**mrjr_data)

print(f"Done! Total students in database: {Student.objects.count()}")
