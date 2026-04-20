from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from catalog.models import Product
from .models import Cart, CartItem
from .serializers import CartSerializer, AddToCartSerializer, UpdateCartItemSerializer


def get_or_create_cart(user):
    """Получить или создать корзину для пользователя."""
    cart, _ = Cart.objects.get_or_create(user=user)
    return cart


class CartView(APIView):
    """
    GET  /api/cart/    — состав корзины (кол-во товаров + сумма)
    DELETE /api/cart/  — полная очистка корзины
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        cart = get_or_create_cart(request.user)
        serializer = CartSerializer(cart, context={'request': request})
        return Response(serializer.data)

    def delete(self, request):
        cart = get_or_create_cart(request.user)
        cart.items.all().delete()
        return Response(
            {'detail': 'Корзина очищена.'},
            status=status.HTTP_204_NO_CONTENT,
        )


class CartAddView(APIView):
    """
    POST /api/cart/add/
    Добавить продукт в корзину или увеличить количество если уже есть.
    Body: { "product_id": int, "quantity": int }
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = AddToCartSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        product_id = serializer.validated_data['product_id']
        quantity = serializer.validated_data['quantity']

        product = get_object_or_404(Product, id=product_id)
        cart = get_or_create_cart(request.user)

        item, created = CartItem.objects.get_or_create(
            cart=cart, product=product,
            defaults={'quantity': quantity},
        )
        if not created:
            item.quantity += quantity
            item.save()

        cart_serializer = CartSerializer(cart, context={'request': request})
        return Response(cart_serializer.data, status=status.HTTP_200_OK)


class CartItemUpdateView(APIView):
    """
    PATCH /api/cart/items/<item_id>/
    Изменить количество товара в корзине.
    Body: { "quantity": int }

    DELETE /api/cart/items/<item_id>/
    Удалить товар из корзины.
    """
    permission_classes = [IsAuthenticated]

    def get_item(self, request, item_id):
        cart = get_or_create_cart(request.user)
        return get_object_or_404(CartItem, id=item_id, cart=cart)

    def patch(self, request, item_id):
        item = self.get_item(request, item_id)
        serializer = UpdateCartItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        item.quantity = serializer.validated_data['quantity']
        item.save()
        cart_serializer = CartSerializer(item.cart, context={'request': request})
        return Response(cart_serializer.data)

    def delete(self, request, item_id):
        item = self.get_item(request, item_id)
        item.delete()
        cart = get_or_create_cart(request.user)
        cart_serializer = CartSerializer(cart, context={'request': request})
        return Response(cart_serializer.data)
