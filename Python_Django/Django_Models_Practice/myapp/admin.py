from django.contrib import admin
from .models import Course, Student, Book


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'email', 'course')
    search_fields = ('name', 'email')
    list_filter = ('age', 'course')


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'author',
        'genre',
        'published_date',
        'is_available'
    )

    search_fields = ('title', 'author')
    list_filter = ('genre', 'is_available')