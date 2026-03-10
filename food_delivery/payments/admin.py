from django.contrib import admin
from .models import Payment

class PaymentAdmin(admin.ModelAdmin):
    list_display = ['id', 'order', 'amount', 'method', 'status', 'created_at']
    list_filter = ['status', 'method', 'created_at']
    search_fields = ['order__id', 'order__user__username']
    readonly_fields = ['created_at']

admin.site.register(Payment, PaymentAdmin)