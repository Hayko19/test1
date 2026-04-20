from rest_framework import generics
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer


class CategoryListView(generics.ListAPIView):
    """
    Список всех категорий с подкатегориями. Пагинация включена.
    Доступен всем пользователям.
    """
    queryset = Category.objects.prefetch_related('subcategories').all()
    serializer_class = CategorySerializer


class ProductListView(generics.ListAPIView):
    """
    Список всех продуктов с пагинацией.
    Доступен всем пользователям.
    """
    queryset = Product.objects.select_related(
        'subcategory', 'subcategory__category'
    ).all()
    serializer_class = ProductSerializer
