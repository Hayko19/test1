from django.contrib import admin
from .models import Cart, CartItem


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    readonly_fields = ('get_subtotal',)
    fields = ('product', 'quantity', 'get_subtotal')

    @admin.display(description='Сумма')
    def get_subtotal(self, obj):
        return f'{obj.get_subtotal()} ₽'


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'created_at', 'get_total_quantity', 'get_total_price')
    readonly_fields = ('created_at', 'get_total_quantity', 'get_total_price')
    inlines = [CartItemInline]

    @admin.display(description='Кол-во товаров')
    def get_total_quantity(self, obj):
        return obj.get_total_quantity()

    @admin.display(description='Сумма')
    def get_total_price(self, obj):
        return f'{obj.get_total_price()} ₽'


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'cart', 'product', 'quantity', 'get_subtotal')
    list_select_related = ('cart', 'product')

    @admin.display(description='Сумма')
    def get_subtotal(self, obj):
        return f'{obj.get_subtotal()} ₽'
