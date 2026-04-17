from django.urls import path
from .views import product_list, catalog_view, product_detail, register, delivery_view

urlpatterns = [
    path('', product_list, name='products'),
    path('catalog/', catalog_view, name='catalog'),
    path('delivery/', delivery_view, name='delivery'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
    path('register/', register, name='register'),
]