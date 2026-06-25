from django.contrib import admin
from .models import Book, Category, ISBN

class ISBNInline(admin.StackedInline):
    model = ISBN
    extra = 0
    max_num = 1
    verbose_name = "ISBN Record"
    verbose_name_plural = "ISBN Records"

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'rate', 'views', 'get_isbn_number')
    list_filter = ('user', 'categories')
    search_fields = ('title', 'desc')
    inlines = [ISBNInline]

    @admin.display(description='ISBN')
    def get_isbn_number(self, obj):
        return obj.isbn.isbn_number if hasattr(obj, 'isbn') else 'No ISBN assigned'

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(ISBN)
class ISBNAdmin(admin.ModelAdmin):
    list_display = ('isbn_number', 'book_title', 'author_title', 'book')
    search_fields = ('isbn_number', 'book_title', 'author_title')

