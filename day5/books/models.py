from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator, MaxLengthValidator

class Category(models.Model):
    name = models.CharField(
        max_length=100,
        validators=[MinLengthValidator(2, "Category name must be at least 2 characters long.")]
    )

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Book(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='books', null=True, blank=True)
    title = models.CharField(
        max_length=200,
        validators=[
            MinLengthValidator(10, "Book title must be at least 10 characters long."),
            MaxLengthValidator(50, "Book title cannot exceed 50 characters.")
        ]
    )
    desc = models.TextField(blank=True, null=True)
    rate = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    views = models.IntegerField(default=0)
    categories = models.ManyToManyField(Category, related_name='books')

    def __str__(self):
        return self.title

class ISBN(models.Model):
    book = models.OneToOneField(Book, on_delete=models.CASCADE, related_name='isbn')
    author_title = models.CharField(max_length=100)
    book_title = models.CharField(max_length=200)
    isbn_number = models.CharField(max_length=50, unique=True, blank=True)

    class Meta:
        verbose_name = "ISBN"
        verbose_name_plural = "ISBNs"

    def __str__(self):
        return f"{self.isbn_number} - {self.book_title}"