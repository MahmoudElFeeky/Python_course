from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied
from .models import Book, Category, ISBN
from .forms import BookForm, CategoryForm, UserSignUpForm, UserLoginForm

# Show all and filter by category
def book_list(request):
    books = Book.objects.select_related('user', 'isbn').prefetch_related('categories').all()
    categories = Category.objects.all()

    # Category filter
    category_id = request.GET.get('category')
    if category_id and category_id.isdigit():
        books = books.filter(categories__id=category_id)

    # Search filter
    search_query = request.GET.get('search')
    if search_query:
        books = books.filter(title__icontains=search_query)

    return render(request, 'books/book_list.html', {
        'books': books,
        'categories': categories,
        'selected_category': int(category_id) if category_id and category_id.isdigit() else None,
        'search_query': search_query or ''
    })

# Display book details
def book_detail(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    # Increase view count
    book.views += 1
    book.save(update_fields=['views'])
    return render(request, 'books/book_detail.html', {'book': book})

# Create a new book (requires login)
@login_required(login_url='login')
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.user = request.user
            book.save()
            form.save_m2m() # Save Many-to-Many relations
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'books/book_form.html', {'form': form})

# Edit book (requires login + ownership check)
@login_required(login_url='login')
def book_edit(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    
    # Ownership authorization check
    if book.user != request.user and not request.user.is_superuser:
        raise PermissionDenied("You do not have permission to edit this book.")

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm(instance=book)
    return render(request, 'books/book_form.html', {'form': form, 'book': book})

# Delete book (requires login + custom permission privilege)
@login_required(login_url='login')
@permission_required('books.delete_book', raise_exception=True)
def book_delete(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    book.delete()
    return redirect('book_list')

# Create a new category (requires login)
@login_required(login_url='login')
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = CategoryForm()
    return render(request, 'books/category_form.html', {'form': form})

# Sign Up View
def signup_view(request):
    if request.user.is_authenticated:
        return redirect('book_list')
    if request.method == 'POST':
        form = UserSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('book_list')
    else:
        form = UserSignUpForm()
    return render(request, 'books/signup.html', {'form': form})

# Login View
def login_view(request):
    if request.user.is_authenticated:
        return redirect('book_list')
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('book_list')
    else:
        form = UserLoginForm()
    return render(request, 'books/login.html', {'form': form})

# Logout View
def logout_view(request):
    logout(request)
    return redirect('book_list')