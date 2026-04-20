from django.urls import path
from .views import (
    product_list, catalog_view, product_detail,
    register, delivery_view, cart_detail,
    cart_add, cart_remove, checkout
)

urlpatterns = [
    path('', product_list, name='products'),
    path('catalog/', catalog_view, name='catalog'),
    path('delivery/', delivery_view, name='delivery'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
    path('register/', register, name='register'),
    path('cart/', cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', cart_add, name='cart_add'),
    path('cart/remove/<int:product_id>/', cart_remove, name='cart_remove'),
    path('checkout/', checkout, name='checkout'),
]