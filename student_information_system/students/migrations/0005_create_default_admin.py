from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.db import migrations


def create_default_admin(apps, schema_editor):
    app_label, model_name = settings.AUTH_USER_MODEL.split(".")
    User = apps.get_model(app_label, model_name)
    if not User.objects.filter(username="mrjr@admin").exists():
        User.objects.create(
            username="mrjr@admin",
            email="mrjr@admin",
            password=make_password("mrjrpass123"),
            is_staff=True,
            is_superuser=True,
            is_active=True,
        )


def remove_default_admin(apps, schema_editor):
    app_label, model_name = settings.AUTH_USER_MODEL.split(".")
    User = apps.get_model(app_label, model_name)
    User.objects.filter(username="mrjr@admin").delete()


class Migration(migrations.Migration):
    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        (
            "students",
            "0004_teacher_alter_student_options_alter_student_mrjr_age_and_more",
        ),
    ]

    operations = [
        migrations.RunPython(create_default_admin, remove_default_admin),
    ]
