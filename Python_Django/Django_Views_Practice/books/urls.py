from django.urls import path
from . import views

urlpatterns = [
    # Question 1: Function-Based View
    path('books/fbv/', views.book_list, name='book_list_fbv'),

    # Question 2: ListView
    path('books/', views.BookListView.as_view(), name='book_list'),

    # Question 3: CreateView
    path('books/add/', views.BookCreateView.as_view(), name='book_create'),
]