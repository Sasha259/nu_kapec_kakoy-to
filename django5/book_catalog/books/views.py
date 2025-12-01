from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.contrib.auth import login
from .models import Book
from django import forms
from .forms import SignUpForm

def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})

def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'book_detail.html', {'book': book})

def search_books(request):
    query = request.GET.get('q', '').strip().lower()

    if query:
        words = query.split()
        filters = Q()

        for word in words:
            filters &= (
                Q(description__icontains=word) |
                Q(year_of_manufacture__icontains=word) |
                Q(author__name__icontains=word) |
                Q(name__icontains=word)
            )

        books = Book.objects.filter(filters).distinct().order_by('name')
    else:
        books = Book.objects.none()

    return render(request, 'search.html', {'books': books, 'query': query})

def SignUp(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return render('')
    else:
        form = SignUpForm()

    return render(request, 'signup.html', {'form': form})