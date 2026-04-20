from django.test import TestCase
from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from rest_framework.authtoken.models import Token

from .models import Category, Subcategory, Product


def make_image(name='test.jpg'):
    """Возвращает минимальный валидный JPEG для тестов."""
    small_gif = (
        b'\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00'
        b'\xff\xdb\x00C\x00\x08\x06\x06\x07\x06\x05\x08\x07\x07\x07\t\t'
        b'\x08\n\x0c\x14\r\x0c\x0b\x0b\x0c\x19\x12\x13\x0f\x14\x1d\x1a'
        b'\x1f\x1e\x1d\x1a\x1c\x1c $.\' ",#\x1c\x1c(7),01444\x1f\'9=82<'
        b'.342\x1edL\x82\xffP\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
        b'\x00\x00\x00\x00\x00\x00\x00\xff\xd9'
    )
    return SimpleUploadedFile(name, small_gif, content_type='image/jpeg')


class CategoryListGETTest(APITestCase):
    """
    Тест GET /api/categories/ — должен вернуть 200 и список категорий.
    """

    def setUp(self):
        img = make_image('cat.jpg')
        self.category = Category.objects.create(
            name='Фрукты', slug='frukty', image=img
        )
        img2 = make_image('sub.jpg')
        Subcategory.objects.create(
            name='Цитрусовые', slug='tsitrusovye',
            image=img2, category=self.category
        )

    def test_category_list_returns_200(self):
        response = self.client.get('/api/categories/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_category_list_contains_results(self):
        response = self.client.get('/api/categories/')
        data = response.json()
        self.assertIn('results', data)
        self.assertGreaterEqual(data['count'], 1)

    def test_category_has_subcategories(self):
        response = self.client.get('/api/categories/')
        data = response.json()
        cat = data['results'][0]
        self.assertIn('subcategories', cat)
        self.assertEqual(len(cat['subcategories']), 1)

    def test_category_list_pagination_keys(self):
        response = self.client.get('/api/categories/')
        data = response.json()
        for key in ('count', 'next', 'previous', 'results'):
            self.assertIn(key, data)


class TokenAuthPOSTTest(APITestCase):
    """
    Тест POST /api/auth/token/ — получение токена авторизации.
    """

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser', password='testpass123'
        )

    def test_obtain_token_with_valid_credentials(self):
        response = self.client.post(
            '/api/auth/token/',
            {'username': 'testuser', 'password': 'testpass123'},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('token', response.json())

    def test_obtain_token_with_invalid_credentials(self):
        response = self.client.post(
            '/api/auth/token/',
            {'username': 'testuser', 'password': 'wrongpass'},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_obtained_token_authenticates_cart(self):
        """Токен, полученный через API, позволяет обратиться к /api/cart/."""
        r = self.client.post(
            '/api/auth/token/',
            {'username': 'testuser', 'password': 'testpass123'},
            format='json',
        )
        token = r.json()['token']
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token}')
        cart_response = self.client.get('/api/cart/')
        self.assertEqual(cart_response.status_code, status.HTTP_200_OK)
