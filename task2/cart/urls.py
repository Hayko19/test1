from django.urls import path
from .views import CartView, CartAddView, CartItemUpdateView

urlpatterns = [
    path('cart/', CartView.as_view(), name='cart-detail'),
    path('cart/add/', CartAddView.as_view(), name='cart-add'),
    path('cart/items/<int:item_id>/', CartItemUpdateView.as_view(), name='cart-item-detail'),
]
