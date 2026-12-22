from django.urls import path
from . import views

urlpatterns = [
    path(
        'courses/',
        views.course_student_list,
        name='course_student_list'
    ),
]