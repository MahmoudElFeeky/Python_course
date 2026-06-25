from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Movie, Category, Cast

class MovieAPITests(APITestCase):
    def setUp(self):
        # Create Category and Cast instances to test relationships
        self.category1 = Category.objects.create(name="Action")
        self.category2 = Category.objects.create(name="Sci-Fi")
        self.cast1 = Cast.objects.create(name="Keanu Reeves", role="Actor")
        self.cast2 = Cast.objects.create(name="Laurence Fishburne", role="Actor")

        # Create a base movie to test detail views
        self.movie = Movie.objects.create(
            title="The Matrix",
            description="A computer hacker learns from mysterious rebels about the true nature of his reality.",
            release_date="1999-03-31",
            duration_minutes=136
        )
        self.movie.categories.add(self.category1, self.category2)
        self.movie.casts.add(self.cast1, self.cast2)

        # URLs
        self.list_url = reverse('movie-list')
        self.detail_url = reverse('movie-detail', kwargs={'pk': self.movie.pk})

    def test_list_movies(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], "The Matrix")

    def test_create_movie(self):
        data = {
            "title": "Inception",
            "description": "A thief who steals corporate secrets through the use of dream-sharing technology.",
            "release_date": "2010-07-16",
            "duration_minutes": 148,
            "categories": [self.category2.id],
            "casts": [self.cast1.id]
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Movie.objects.count(), 2)
        
        # Verify database save
        new_movie = Movie.objects.get(title="Inception")
        self.assertEqual(list(new_movie.categories.values_list('id', flat=True)), [self.category2.id])

    def test_retrieve_movie_detail(self):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], "The Matrix")
        self.assertIn(self.category1.id, response.data['categories'])

    def test_full_update_movie_put(self):
        # PUT requires all required fields. Let's change the title and keep/update other fields.
        data = {
            "title": "The Matrix Resurrections",
            "description": "Return to a world of two realities.",
            "release_date": "2021-12-22",
            "duration_minutes": 148,
            "categories": [self.category1.id],
            "casts": [self.cast1.id]
        }
        response = self.client.put(self.detail_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.movie.refresh_from_db()
        self.assertEqual(self.movie.title, "The Matrix Resurrections")
        self.assertEqual(self.movie.description, "Return to a world of two realities.")
        self.assertEqual(list(self.movie.categories.values_list('id', flat=True)), [self.category1.id])

    def test_partial_update_movie_patch(self):
        # PATCH only updates the fields provided
        data = {
            "title": "The Matrix (Special Edition)"
        }
        response = self.client.patch(self.detail_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.movie.refresh_from_db()
        self.assertEqual(self.movie.title, "The Matrix (Special Edition)")
        # Make sure description did NOT change
        self.assertEqual(self.movie.description, "A computer hacker learns from mysterious rebels about the true nature of his reality.")

    def test_delete_movie(self):
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Movie.objects.count(), 0)
