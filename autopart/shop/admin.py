from django.contrib import admin
from .models import Category, Brand, Product, Order, OrderItem, Tag

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    raw_id_fields = ('product',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', 'quantity', 'category', 'get_status')
    list_filter = ('category', 'brand')
    search_fields = ('name',)
    filter_horizontal = ('tags',)
    readonly_fields = ('created_at',)
    @admin.display(description='Статус')
    def get_status(self, obj):
        return "OK" if obj.quantity > 0 else "Low"

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'created_at')
    inlines = [OrderItemInline]
    date_hierarchy = 'created_at'
    raw_id_fields = ('user',)

admin.site.register(Category)
admin.site.register(Brand)
admin.site.register(Tag)