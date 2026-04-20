from django.db import models


class Category(models.Model):
    """Категория товаров."""
    name = models.CharField(max_length=200, verbose_name='Наименование')
    slug = models.SlugField(max_length=200, unique=True, verbose_name='Slug')
    image = models.ImageField(upload_to='categories/', verbose_name='Изображение')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']

    def __str__(self):
        return self.name


class Subcategory(models.Model):
    """Подкатегория товаров, привязанная к категории."""
    name = models.CharField(max_length=200, verbose_name='Наименование')
    slug = models.SlugField(max_length=200, unique=True, verbose_name='Slug')
    image = models.ImageField(upload_to='subcategories/', verbose_name='Изображение')
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='subcategories',
        verbose_name='Категория',
    )

    class Meta:
        verbose_name = 'Подкатегория'
        verbose_name_plural = 'Подкатегории'
        ordering = ['name']

    def __str__(self):
        return f'{self.category.name} → {self.name}'


class Product(models.Model):
    """Продукт, относящийся к подкатегории."""
    name = models.CharField(max_length=200, verbose_name='Наименование')
    slug = models.SlugField(max_length=200, unique=True, verbose_name='Slug')
    subcategory = models.ForeignKey(
        Subcategory,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name='Подкатегория',
    )
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    image_small = models.ImageField(
        upload_to='products/small/', verbose_name='Изображение (маленькое)'
    )
    image_medium = models.ImageField(
        upload_to='products/medium/', verbose_name='Изображение (среднее)'
    )
    image_large = models.ImageField(
        upload_to='products/large/', verbose_name='Изображение (большое)'
    )

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        ordering = ['name']

    def __str__(self):
        return self.name

    @property
    def category(self):
        return self.subcategory.category
