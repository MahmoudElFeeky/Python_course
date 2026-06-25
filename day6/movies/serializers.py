from rest_framework import serializers
from .models import Category, Cast, Movie, Series

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class CastSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cast
        fields = ['id', 'name', 'role']

class MovieSerializer(serializers.ModelSerializer):
    # Use PrimaryKeyRelatedField for writes, but we can also display details if needed.
    # To keep it standard and robust, ModelSerializer defaults to PrimaryKeyRelatedField
    # for relational fields, allowing easy listing and updating of relationships.
    class Meta:
        model = Movie
        fields = [
            'id', 
            'title', 
            'description', 
            'release_date', 
            'categories', 
            'casts', 
            'poster_image', 
            'duration_minutes'
        ]

class SeriesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Series
        fields = [
            'id', 
            'title', 
            'description', 
            'release_date', 
            'categories', 
            'casts', 
            'poster_image', 
            'seasons_count', 
            'episodes_count'
        ]
