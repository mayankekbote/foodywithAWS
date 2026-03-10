from django.contrib import admin
from .models import User,Address,EmailOTP

class AddressInline(admin.TabularInline):
    model = Address
    extra = 1

class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'role', 'is_active', 'date_joined']
    list_filter = ['role', 'is_active', 'date_joined']
    search_fields = ['username', 'email']
    inlines = [AddressInline]

class AddressAdmin(admin.ModelAdmin):
    list_display = ['user', 'address_line', 'city', 'pincode']
    list_filter = ['city']
    search_fields = ['user__username', 'city', 'address_line']

class EmailOTPAdmin(admin.ModelAdmin):
    list_display = ['user', 'otp', 'created_at', 'is_used']
    list_filter = ['is_used', 'created_at']
    search_fields = ['user__username', 'user__email']
    readonly_fields = ['created_at', 'expires_at']

admin.site.register(User, UserAdmin)
admin.site.register(Address, AddressAdmin)
admin.site.register(EmailOTP, EmailOTPAdmin)
