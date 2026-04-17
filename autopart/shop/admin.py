from django.contrib import admin
from .models import Category, Brand, Product, Order

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Убедитесь, что эти поля есть в models.py
    list_display = ('id', 'name', 'price', 'quantity', 'category', 'brand')
    list_filter = ('category', 'brand')
    search_fields = ('name',)
    list_display_links = ('name',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'created_at')
    list_filter = ('status',)
    # ОШИБКА БЫЛА ТУТ: нельзя искать просто по 'user' (это объект),
    # нужно искать по имени пользователя: 'user__username'
    search_fields = ('user__username',)