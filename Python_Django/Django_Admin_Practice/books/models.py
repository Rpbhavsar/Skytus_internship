from django.db import models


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