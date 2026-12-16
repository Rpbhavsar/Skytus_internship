from django.urls import path
from . import views

urlpatterns = [
    path(
        'protected/',
        views.protected_books,
        name='protected_books'
    ),
]