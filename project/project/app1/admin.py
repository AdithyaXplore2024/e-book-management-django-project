from django.contrib import admin
from .models import Book, Category, Review

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'category', 'price', 'rating', 'book_number')
    list_filter = ('category', 'rating')
    search_fields = ('title', 'author', 'book_number')
    readonly_fields = ('created_at', 'updated_at')  # If these fields exist in your model
    fieldsets = (
        ('Book Info', {
            'fields': ('title', 'author', 'category', 'description')
        }),
        ('Media', {
            'fields': ('cover_image', 'ebook_file')
        }),
        ('Meta Data', {
            'fields': ('price', 'rating', 'book_number', 'created_at', 'updated_at')
        }),
    )

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'book', 'user', 'rating', 'date_posted')
    list_filter = ('rating',)
    search_fields = ('book__title', 'user__username', 'comment')
    readonly_fields = ('date_posted',)
