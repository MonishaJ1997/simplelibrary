from django.shortcuts import render

# Create your views here.
# books/views.py
from django.shortcuts import render
from .models import Book
from rest_framework import viewsets, filters
from .serializers import BookSerializer

# HTML view
def book_list(request):
    books = Book.objects.all()
    return render(request, "books/book_list.html", {"books": books})

# DRF API
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["title", "genre"]   # enables ?search= query
