from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.core.paginator import Paginator,EmptyPage
import uuid
from datetime import date

from .models import Book, Category


# Home page
def home(request):
    books = Book.objects.all()
    return render(request, "home.html", {'books': books})



def all_books(request):
    books = Book.objects.all().order_by('title')  # Fetch all books ordered by title
    return render(request, 'all_books.html', {'books': books})





@login_required(login_url='admin_login')
def register(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        description = request.POST.get('description')
        category_name = request.POST.get('category')
        cover_image = request.FILES.get('cover_image')
        ebook_file = request.FILES.get('ebook_file')
        price = request.POST.get('price')
        rating = request.POST.get('rating')
        year = request.POST.get('year')

        if title and author and description and category_name and price and rating and year:
            try:
                category_instance = Category.objects.get(name=category_name)
            except Category.DoesNotExist:
                messages.error(request, "Selected category does not exist.")
                return redirect('register_book')

            # Generate unique book number
            book_number = str(uuid.uuid4())[:8]

            # Save book
            Book.objects.create(
                title=title,
                author=author,
                description=description,
                category=category_instance,
                cover_image=cover_image,
                ebook_file=ebook_file,
                price=price,
                rating=rating,
                book_number=book_number,
                year=year
                # created_at and updated_at handled by Django
            )
            messages.success(request, f"Book added successfully with Book Number: {book_number}")
            return redirect('register_book')
        else:
            messages.error(request, "Please fill out all fields correctly.")

    categories = Category.objects.all()
    current_year = date.today().year
    return render(request, 'register_book.html', {'categories': categories, 'current_year': current_year})


# Search for books
@login_required(login_url='admin_login')
def search_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        category = request.POST.get('category')
        books = Book.objects.all()

        if title:
            books = books.filter(title__icontains=title)
        if author:
            books = books.filter(author__icontains=author)
        if category:
            books = books.filter(category__name__icontains=category)

        return render(request, 'view_books.html', {'books': books})
    else:
        categories = Category.objects.all()
        return render(request, 'search_books.html', {'categories': categories})


# Delete a book
@login_required(login_url='admin_login')
def delete_book(request, book_id):
    # Get the book object that we want to delete
    book = get_object_or_404(Book, id=book_id)

    if request.method == 'POST':
        # Delete the book
        book.delete()
        messages.success(request, "The book has been deleted successfully.")
        return redirect('home')  # Redirect to the home page (or another page)

    # GET request: display the confirmation page
    return render(request, 'delete_book.html', {'book': book})



def delete_book_page(request):
    categories = Category.objects.values_list('name', flat=True).distinct()  # Get all categories

    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        category_name = request.POST.get('category')

        try:
            book = Book.objects.get(title=title, author=author, category__name=category_name)
            book.delete()
            messages.success(request, "Book deleted successfully.")
        except Book.DoesNotExist:
            messages.error(request, "Book not found. Please check the details and try again.")

        return redirect('delete_book')

    return render(request, 'delete_book_page.html', {'categories': categories})


@login_required(login_url='admin_login')
def update_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if request.method == 'POST':
        book.title = request.POST.get('title', book.title)
        book.author = request.POST.get('author', book.author)
        book.description = request.POST.get('description', book.description)

        # Category: get instance from name
        category_name = request.POST.get('category')
        if category_name:
            try:
                category_instance = Category.objects.get(name=category_name)
                book.category = category_instance
            except Category.DoesNotExist:
                messages.error(request, "Selected category does not exist.")
                return redirect('update_book', book_id=book.id)

        # Year
        year = request.POST.get('year')
        if year:
            book.year = year

        # Price and Rating
        book.price = request.POST.get('price', book.price)
        book.rating = request.POST.get('rating', book.rating)

        # Optional file updates
        if 'cover_image' in request.FILES:
            book.cover_image = request.FILES['cover_image']
        if 'ebook_file' in request.FILES:
            book.ebook_file = request.FILES['ebook_file']

        # Save updates
        book.save()
        messages.success(request, "Book details have been updated successfully.")
        return redirect('all_books')

    categories = Category.objects.all()
    return render(request, 'update_book.html', {
        'book': book,
        'categories': categories,
    })



# Admin registration
def admin_register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Admin account created successfully!")
            return redirect('home')
        else:
            messages.error(request, "Registration failed. Please correct the errors below.")
    else:
        form = UserCreationForm()
    return render(request, 'admin_register.html', {'form': form})


# Admin logout
def admin_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('home')
