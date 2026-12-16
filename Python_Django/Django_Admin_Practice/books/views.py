from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Book


@login_required(login_url='/admin/login/')
def protected_books(request):
    books = Book.objects.all()

    return render(
        request,
        'books/protected_books.html',
        {'books': books}
    )