from django.db import models


# Course Model
class Course(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# Student Model
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='students'
    )

    def __str__(self):
        return self.name


# Book Model
class Book(models.Model):

    GENRE_CHOICES = [
        ('Fiction', 'Fiction'),
        ('Science', 'Science'),
        ('Technology', 'Technology'),
    ]

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    genre = models.CharField(
        max_length=20,
        choices=GENRE_CHOICES
    )
    published_date = models.DateField(
        null=True,
        blank=True
    )
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.title