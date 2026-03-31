from django.shortcuts import render
from .models import Book

def book_list(request):
    books = Book.objects.all()   # 👈 THIS LINE IS IMPORTANT
    return render(request, 'books/purchase.html', {'books': books})