from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework.authtoken.models import Token

from catalog.models import Category, Subcategory, Product
from .models import Cart, CartItem


def make_image(name='test.jpg'):
    """Возвращает минимальный валидный JPEG для тестов."""
    small_jpeg = (
        b'\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00'
        b'\xff\xdb\x00C\x00\x08\x06\x06\x07\x06\x05\x08\x07\x07\x07\t\t'
        b'\x08\n\x0c\x14\r\x0c\x0b\x0b\x0c\x19\x12\x13\x0f\x14\x1d\x1a'
        b'\x1f\x1e\x1d\x1a\x1c\x1c $.\' ",#\x1c\x1c(7),01444\x1f\'9=82<'
        b'.342\x1edL\x82\xffP\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
        b'\x00\x00\x00\x00\x00\x00\x00\xff\xd9'
    )
    return SimpleUploadedFile(name, small_jpeg, content_type='image/jpeg')


def make_product(name='Яблоко', slug='yabloko', price='50.00'):
    """Создаёт Category → Subcategory → Product и возвращает Product."""
    category = Category.objects.create(
        name='Фрукты', slug='frukty', image=make_image('cat.jpg')
    )
    subcategory = Subcategory.objects.create(
        name='Свежие', slug='svezhie', image=make_image('sub.jpg'), category=category
    )
    product = Product.objects.create(
        name=name,
        slug=slug,
        subcategory=subcategory,
        price=price,
        image_small=make_image('small.jpg'),
        image_medium=make_image('medium.jpg'),
        image_large=make_image('large.jpg'),
    )
    return product


class CartGETTest(APITestCase):
    """
    Тест GET /api/cart/ — просмотр состава корзины.
    """

    def setUp(self):
        self.user = User.objects.create_user(username='cartuser', password='pass123')
        self.token = Token.objects.create(user=self.user)
        self.product = make_product()

    def test_unauthenticated_returns_401(self):
        """Неавторизованный запрос получает 401."""
        response = self.client.get('/api/cart/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authenticated_empty_cart_returns_200(self):
        """Авторизованный пользователь получает 200 и пустую корзину."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')
        response = self.client.get('/api/cart/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertIn('items', data)
        self.assertIn('total_quantity', data)
        self.assertIn('total_price', data)
        self.assertEqual(data['total_quantity'], 0)
        self.assertEqual(len(data['items']), 0)

    def test_cart_shows_added_item(self):
        """После добавления товара GET возвращает его с корректным количеством."""
        cart = Cart.objects.create(user=self.user)
        CartItem.objects.create(cart=cart, product=self.product, quantity=3)

        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')
        response = self.client.get('/api/cart/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data['total_quantity'], 3)
        self.assertEqual(len(data['items']), 1)
        self.assertEqual(data['items'][0]['quantity'], 3)


class CartAddPOSTTest(APITestCase):
    """
    Тест POST /api/cart/add/ — добавление товара в корзину.
    """

    def setUp(self):
        self.user = User.objects.create_user(username='cartuser2', password='pass123')
        self.token = Token.objects.create(user=self.user)
        self.product = make_product(name='Апельсин', slug='apelsin')

    def test_unauthenticated_add_returns_401(self):
        """Неавторизованный запрос получает 401."""
        response = self.client.post(
            '/api/cart/add/',
            {'product_id': self.product.id, 'quantity': 1},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_add_product_to_cart(self):
        """Авторизованный POST добавляет товар и возвращает обновлённую корзину."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')
        response = self.client.post(
            '/api/cart/add/',
            {'product_id': self.product.id, 'quantity': 2},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data['total_quantity'], 2)
        self.assertEqual(len(data['items']), 1)

    def test_add_same_product_increments_quantity(self):
        """Добавление одного товара дважды накапливает количество."""
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')
        self.client.post(
            '/api/cart/add/',
            {'product_id': self.product.id, 'quantity': 1},
            format='json',
        )
        response = self.client.post(
            '/api/cart/add/',
            {'product_id': self.product.id, 'quantity': 3},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data['total_quantity'], 4)
