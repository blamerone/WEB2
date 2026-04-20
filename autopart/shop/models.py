from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone

class ProductManager(models.Manager):
    def available(self):
        return self.filter(quantity__gt=0)

class Category(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название категории")
    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ['name']
    def __str__(self):
        return self.name

class Brand(models.Model):
    name = models.CharField(max_length=255, verbose_name="Бренд")
    def __str__(self): return self.name

class Tag(models.Model):
    name = models.CharField(max_length=50, verbose_name="Тег")
    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"
    def __str__(self): return self.name

class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name="Товар")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    quantity = models.PositiveIntegerField(verbose_name="Количество")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="Категория")
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, verbose_name="Бренд")
    tags = models.ManyToManyField(Tag, blank=True, verbose_name="Теги")
    image = models.ImageField(upload_to='products/', null=True, blank=True, verbose_name="Фото")
    description = models.TextField(blank=True, verbose_name="Описание")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Создан")

    objects = models.Manager()
    available_objects = ProductManager()

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} — {self.brand.name}"

    def get_absolute_url(self):
        return reverse('product_detail', args=[str(self.id)])

class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('paid', 'Оплачен'),
        ('sent', 'Отправлен'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Клиент")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата заказа")
    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"
    def __str__(self):
        return f"Заказ №{self.id}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)