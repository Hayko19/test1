from django.contrib import admin
from .models import Category, Subcategory, Product


class SubcategoryInline(admin.TabularInline):
    model = Subcategory
    extra = 1
    prepopulated_fields = {'slug': ('name',)}
    fields = ('name', 'slug', 'image')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'slug')
    inlines = [SubcategoryInline]


@admin.register(Subcategory)
class SubcategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug', 'category')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'slug')
    list_filter = ('category',)
    list_select_related = ('category',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug', 'subcategory', 'get_category', 'price')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'slug')
    list_filter = ('subcategory__category', 'subcategory')
    list_select_related = ('subcategory', 'subcategory__category')
    fields = (
        'name', 'slug', 'subcategory', 'price',
        'image_small', 'image_medium', 'image_large',
    )

    @admin.display(description='Категория')
    def get_category(self, obj):
        return obj.subcategory.category.name
