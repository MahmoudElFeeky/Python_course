from django.contrib import admin
from .models import Category, Cast, Movie, Series

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Cast)
class CastAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'role')
    list_filter = ('role',)
    search_fields = ('name',)

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'release_date', 'duration_minutes')
    list_filter = ('release_date', 'categories')
    search_fields = ('title', 'description')
    filter_horizontal = ('categories', 'casts')

@admin.register(Series)
class SeriesAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'release_date', 'seasons_count', 'episodes_count')
    list_filter = ('release_date', 'categories')
    search_fields = ('title', 'description')
    filter_horizontal = ('categories', 'casts')
