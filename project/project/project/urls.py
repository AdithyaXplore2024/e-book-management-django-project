from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from app1 import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),  # Admin site URL

    # Home and Book pages
    path('', views.home, name='home'),  # Home page
    path('book/', views.all_books, name='all_books'),  # All books listing
    path('book/register/', views.register, name='register_book'),  # Register a new book
    
    # Book CRUD operations
    path('book/update/<int:book_id>/', views.update_book, name='update_book'),  # Update book details
    path('book/delete/<int:book_id>/', views.delete_book, name='delete_book'),  # Delete a book
    
    # Search functionality
    path('search_book/', views.search_book, name='search_book'),  # Search books
    
    # Authentication URLs
    path('admin/login/', auth_views.LoginView.as_view(template_name='admin_login.html'), name='admin_login'),  # Admin login
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='admin_logout'),  # Admin logout

    # Optional: Admin Registration URL (custom)
    path('admin/register/', views.admin_register, name='admin_register'),  # Admin register
    path('delete-book/', views.delete_book_page, name='delete_book_page')

    

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
