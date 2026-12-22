from django.test import TestCase

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Album, Genre, Label


class VinylAPITests(APITestCase):

    def setUp(self):
        # Создаём тестовые данные перед каждым тестом
        self.label = Label.objects.create(name='Warp Records', country='UK')
        self.genre_electronic = Genre.objects.create(name='Electronic')
        self.genre_ambient = Genre.objects.create(name='Ambient')

        self.album = Album.objects.create(
            title='Selected Ambient Works 85-92',
            artist='Aphex Twin',
            release_year=1992,
            label=self.label
        )
        self.album.genre.add(self.genre_electronic, self.genre_ambient)

        # Генерируем URL с учётом app_name = 'vinyl'
        self.album_list_url = reverse('vinyl:album-list')
        self.album_detail_url = reverse('vinyl:album-detail', kwargs={'pk': self.album.pk})

    def test_get_album_list(self):
        """Проверка получения списка альбомов (GET)."""
        response = self.client.get(self.album_list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], 'Selected Ambient Works 85-92')

    def test_create_album(self):
        """Проверка создания нового альбома (POST)."""
        data = {
            'title': 'Music Has the Right to Children',
            'artist': 'Boards of Canada',
            'release_year': 1998,
            'label': self.label.id,
            'genre': [self.genre_electronic.id]
        }
        response = self.client.post(self.album_list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Album.objects.count(), 2)

    def test_patch_album(self):
        """Проверка частичного обновления альбома (PATCH)."""
        data = {'release_year': 1993}
        response = self.client.patch(self.album_detail_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        self.album.refresh_from_db()
        self.assertEqual(self.album.release_year, 1993)

    def test_delete_album(self):
        """Проверка удаления альбома (DELETE)."""
        response = self.client.delete(self.album_detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Album.objects.count(), 0)
