from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model, login, logout
from django.contrib.auth.decorators import user_passes_test
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import AdminLoginForm, StudentForm, TeacherForm
from .models import Student, Teacher


def _is_admin(user):
    return user.is_authenticated and user.is_staff


admin_required = user_passes_test(_is_admin, login_url="admin_login")


def admin_login(request):
    if _is_admin(request.user):
        return redirect("student_list")

    next_url = request.POST.get("next") or request.GET.get("next", "")
    if request.method == "POST":
        form = AdminLoginForm(request.POST)
        if form.is_valid():
            identifier = form.cleaned_data["email"].strip()
            password = form.cleaned_data["password"]

            user = authenticate(request, username=identifier, password=password)
            if user is None:
                User = get_user_model()
                matched = User.objects.filter(
                    Q(username__iexact=identifier) | Q(email__iexact=identifier)
                ).first()
                if matched:
                    user = authenticate(
                        request, username=matched.username, password=password
                    )

            if user is not None and user.is_staff:
                login(request, user)
                if next_url and url_has_allowed_host_and_scheme(
                    next_url,
                    allowed_hosts={request.get_host()},
                    require_https=request.is_secure(),
                ):
                    return redirect(next_url)
                return redirect("student_list")

            form.add_error(None, "Invalid admin email or password.")
    else:
        form = AdminLoginForm()

    return render(
        request,
        "students/login.html",
        {"form": form, "next": next_url},
    )


def admin_logout(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "You have been signed out.")
    return redirect("admin_login")


def home(mrjr_request):
    return HttpResponse("Welcome to the Home Page!")


def about(mrjr_request):
    return HttpResponse("This is the About Page.")


# ---------- shared helpers ----------
def _save_form(request, form_class, instance, context, success_msg, redirect_to):
    if request.method == "POST":
        form = form_class(request.POST, instance=instance)
        if form.is_valid():
            obj = form.save()
            messages.success(request, success_msg.format(name=obj.mrjr_name))
            return redirect(redirect_to)
    else:
        form = form_class(instance=instance)
    context["form"] = form
    context["cancel_url"] = redirect_to
    return render(request, "students/form.html", context)


def _confirm_delete(request, obj, kind, redirect_to):
    if request.method == "POST":
        name = obj.mrjr_name
        obj.delete()
        messages.success(request, f"{name} was removed.")
        return redirect(redirect_to)
    return render(
        request,
        "students/confirm_delete.html",
        {"obj": obj, "kind": kind, "cancel_url": redirect_to},
    )


PER_PAGE = 10


def _paginate(request, queryset):
    return Paginator(queryset, PER_PAGE).get_page(request.GET.get("page"))


def _choices(model, field):
    return (
        model.objects.order_by(field).values_list(field, flat=True).distinct()
    )


# ---------- students ----------
@admin_required
def student_list(mrjr_request):
    g = mrjr_request.GET
    q = g.get("q", "").strip()
    course = g.get("course", "")
    year = g.get("year", "")

    students = Student.objects.all()
    if q:
        students = students.filter(
            Q(mrjr_name__icontains=q)
            | Q(mrjr_student_id__icontains=q)
            | Q(mrjr_email__icontains=q)
        )
    if course:
        students = students.filter(mrjr_course=course)
    if year.isdigit():
        students = students.filter(mrjr_year_level=int(year))

    page = _paginate(mrjr_request, students)
    return render(
        mrjr_request,
        "students/student_list.html",
        {
            "page": page,
            "students": page.object_list,
            "q": q,
            "course": course,
            "year": year,
            "courses": _choices(Student, "mrjr_course"),
            "years": _choices(Student, "mrjr_year_level"),
            "filtered": bool(q or course or year),
            "total": Student.objects.count(),
        },
    )


@admin_required
def student_create(request):
    return _save_form(
        request, StudentForm, None,
        {"title": "New student", "eyebrow": "Students", "button_label": "Save student"},
        "{name} was added.", "student_list",
    )


@admin_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return _save_form(
        request, StudentForm, student,
        {"title": f"Edit {student.mrjr_name}", "eyebrow": "Students", "button_label": "Update student"},
        "{name} was updated.", "student_list",
    )


@admin_required
def student_delete(request, pk):
    return _confirm_delete(request, get_object_or_404(Student, pk=pk), "student", "student_list")


# ---------- teachers ----------
@admin_required
def teacher_list(request):
    g = request.GET
    q = g.get("q", "").strip()
    department = g.get("department", "")
    subject = g.get("subject", "")

    teachers = Teacher.objects.all()
    if q:
        teachers = teachers.filter(
            Q(mrjr_name__icontains=q)
            | Q(mrjr_teacher_id__icontains=q)
            | Q(mrjr_email__icontains=q)
        )
    if department:
        teachers = teachers.filter(mrjr_department=department)
    if subject:
        teachers = teachers.filter(mrjr_subject=subject)

    page = _paginate(request, teachers)
    return render(
        request,
        "students/teacher_list.html",
        {
            "page": page,
            "teachers": page.object_list,
            "q": q,
            "department": department,
            "subject": subject,
            "departments": _choices(Teacher, "mrjr_department"),
            "subjects": _choices(Teacher, "mrjr_subject"),
            "filtered": bool(q or department or subject),
            "total": Teacher.objects.count(),
        },
    )


@admin_required
def teacher_create(request):
    return _save_form(
        request, TeacherForm, None,
        {"title": "New teacher", "eyebrow": "Teachers", "button_label": "Save teacher"},
        "{name} was added.", "teacher_list",
    )


@admin_required
def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    return _save_form(
        request, TeacherForm, teacher,
        {"title": f"Edit {teacher.mrjr_name}", "eyebrow": "Teachers", "button_label": "Update teacher"},
        "{name} was updated.", "teacher_list",
    )


@admin_required
def teacher_delete(request, pk):
    return _confirm_delete(request, get_object_or_404(Teacher, pk=pk), "teacher", "teacher_list")
