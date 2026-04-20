from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone

class ProductManager(models.Manager):
    def available(self):
        return self.filter(quantity__gt=0)

class Category(models.Model):
    name = models.CharField(max_length=255, verbose_name="Категория")
    class Meta:
        ordering = ['name']
    def __str__(self): return self.name

class Brand(models.Model):
    name = models.CharField(max_length=255, verbose_name="Бренд")
    def __str__(self): return self.name

class Tag(models.Model):
    name = models.CharField(max_length=50, verbose_name="Тег")
    class Meta: verbose_name_plural = "Теги"
    def __str__(self): return self.name

class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    quantity = models.PositiveIntegerField(verbose_name="Количество")

    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag, blank=True, verbose_name="Теги")

    image = models.ImageField(upload_to='products/', null=True, blank=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    objects = models.Manager()
    available_objects = ProductManager()

    class Meta:
        ordering = ['-created_at']

    def __str__(self): # ✅ __str__
        return f"{self.name} — {self.brand.name}"

    def get_absolute_url(self):
        return reverse('product_detail', args=[str(self.id)])

class Order(models.Model):

    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('paid', 'Оплачен'),
        ('sent', 'Отправлен'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Заказ №{self.id} ({self.get_status_display()})"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"