from django.urls import path
from . import views

urlpatterns = [
    path('v1/movies/', views.movie_list, name='movie-list'),
    path('v1/movies/<int:pk>/', views.movie_detail, name='movie-detail'),
]
