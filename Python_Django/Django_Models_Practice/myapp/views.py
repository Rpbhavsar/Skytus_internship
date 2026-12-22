from django.shortcuts import render
from .models import Course, Student


def course_student_list(request):
    courses = Course.objects.prefetch_related('students').all()

    return render(
        request,
        'myapp/course_student_list.html',
        {'courses': courses}
    )