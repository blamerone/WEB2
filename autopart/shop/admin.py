from django.contrib import admin
from .models import Category, Brand, Product, Order, OrderItem, Tag

class OrderItemInline(admin.TabularInline): #inlines
    model = OrderItem
    extra = 0
    raw_id_fields = ('product',) #raw_id_fields

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', 'quantity', 'category', 'get_stock_status')
    list_display_links = ('name',) # list_display_links
    list_filter = ('category', 'brand') # list_filter
    search_fields = ('name',) # search_fields
    filter_horizontal = ('tags',) # filter_horizontal
    readonly_fields = ('created_at',) # readonly_fields

    @admin.display(description='Статус', ordering='quantity') # @admin.display
    def get_stock_status(self, obj):
        return "✅ Доступен" if obj.quantity > 0 else "❌ Нет"

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'created_at')
    inlines = [OrderItemInline] # inlines
    date_hierarchy = 'created_at' #  date_hierarchy
    raw_id_fields = ('user',) # raw_id_fields

admin.site.register(Category)
admin.site.register(Brand)
admin.site.register(Tag)