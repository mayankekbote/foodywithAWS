from django.contrib import admin
from .models import Restaurant,MenuItem

class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1

class RestaurantAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['name', 'owner__username', 'address']
    inlines = [MenuItemInline]
    readonly_fields = ['created_at']

class MenuItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'restaurant', 'category', 'price', 'is_available']
    list_filter = ['category', 'is_available', 'restaurant']
    search_fields = ['name', 'restaurant__name']

admin.site.register(Restaurant, RestaurantAdmin)
admin.site.register(MenuItem, MenuItemAdmin)