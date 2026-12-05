""" 
URL configuration for student_information_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include    

from students import views as student_views

urlpatterns = [
    path('', student_views.student_list, name='root_student_list'),
    path('login/', student_views.admin_login, name='admin_login'),
    path('logout/', student_views.admin_logout, name='admin_logout'),
    path('admin/', admin.site.urls),
    path('students/', include('students.urls')),
    path('teachers/', include('students.teacher_urls')),
]
