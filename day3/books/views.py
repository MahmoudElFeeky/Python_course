from django.shortcuts import render, redirect

books_db = [
  {'id': 1, 'title': 'Hello', 'author': 'Mahmoud'},
  {'id': 2, 'title': 'Darkness', 'author': 'Michale'},
]

def get_next_id():
  if not books_db:
    return 1
  return max(book['id'] for book in books_db) + 1

# Show all
def book_list(request):
  return render(request, 'books/book_list.html', {'books': books_db})

# display book
def book_detail(request, book_id):
  # by id
  book = next((b for b in books_db if b['id'] == book_id), None)
  return render(request, 'books/book_detail.html', {'book': book})

# Create a new book
def book_create(request):
  if request.method == 'POST':
    new_book = {
      'id': get_next_id(),
      'title': request.POST.get('title'),
      'author': request.POST.get('author')
    }
    books_db.append(new_book)
    return redirect('book_list')
  
  return render(request, 'books/book_form.html')

# Edit
def book_edit(request, book_id):
  book = next((b for b in books_db if b['id'] == book_id), None)
  
  if request.method == 'POST' and book:
    book['title'] = request.POST.get('title')
    book['author'] = request.POST.get('author')
    return redirect('book_list')
    
  return render(request, 'books/book_form.html', {'book': book})

# Delete book
def book_delete(request, book_id):
  global books_db # Need global to modify the variable itself
  books_db = [b for b in books_db if b['id'] != book_id]
  return redirect('book_list')