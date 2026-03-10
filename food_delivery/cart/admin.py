from django.contrib import admin
from .models import Cart,CartItem

class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 1
    readonly_fields = ['subtotal']

class CartAdmin(admin.ModelAdmin):
    list_display = ['user', 'restaurant', 'is_active', 'updated_at']
    list_filter = ['is_active', 'updated_at']
    search_fields = ['user__username', 'restaurant__name']
    inlines = [CartItemInline]
    readonly_fields = ['updated_at']

class CartItemAdmin(admin.ModelAdmin):
    list_display = ['menu_item', 'cart', 'quantity', 'subtotal']
    list_filter = ['cart__restaurant']
    search_fields = ['menu_item__name']
    readonly_fields = ['subtotal']

admin.site.register(Cart, CartAdmin)
admin.site.register(CartItem, CartItemAdmin)