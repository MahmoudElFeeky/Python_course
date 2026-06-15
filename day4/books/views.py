from django.shortcuts import render, redirect, get_object_or_404
from .models import Book

# Show all
def book_list(request):
  books = Book.objects.all() # Fetches all records from MySQL
  return render(request, 'books/book_list.html', {'books': books})

# display book
def book_detail(request, book_id):
  book = get_object_or_404(Book, pk=book_id)
  # Increase view count
  book.views += 1
  book.save()
  return render(request, 'books/book_detail.html', {'book': book})

# Create a new book
def book_create(request):
  if request.method == 'POST':
    Book.objects.create(
      title=request.POST.get('title'),
      desc=request.POST.get('desc'),
      rate=request.POST.get('rate', 0)
    )
    return redirect('book_list')
  return render(request, 'books/book_form.html')

# Edit
def book_edit(request, book_id):
  book = get_object_or_404(Book, pk=book_id)
  if request.method == 'POST':
    book.title = request.POST.get('title')
    book.desc = request.POST.get('desc')
    book.rate = request.POST.get('rate')
    book.save()
    return redirect('book_list')
  return render(request, 'books/book_form.html', {'book': book})

# Delete book
def book_delete(request, book_id):
  book = get_object_or_404(Book, pk=book_id)
  book.delete()
  return redirect('book_list')