from django.urls import path
from .views import *

urlpatterns = [
    path('',home,name='home'),
    path('dashboard/',dashboard,name='dashboard'),
    path('addstudent/',add_student,name='addstudent'),
    path('getstudents/',get_students,name='getstudents'),
    path('delete-student/', delete_student, name='delete_student'),
    path('update-student/',update_student,name='update_student'),
    path('get-student/<int:id>/', get_student, name='get_student'),
]