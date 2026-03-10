from django.contrib import admin
from .models import Order,OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    readonly_fields = ['subtotal']

class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'restaurant', 'status', 'total_amount', 'created_at']
    list_filter = ['status', 'created_at', 'restaurant']
    search_fields = ['user__username', 'restaurant__name', 'id']
    inlines = [OrderItemInline]
    readonly_fields = ['created_at']

class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'menu_item', 'quantity', 'price', 'subtotal']
    list_filter = ['order__restaurant']
    search_fields = ['menu_item__name', 'order__id']
    readonly_fields = ['subtotal']

admin.site.register(Order, OrderAdmin)
admin.site.register(OrderItem, OrderItemAdmin)