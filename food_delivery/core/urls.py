from django.urls import path,include

from .views import customer_dashboard, owner_dashboard, admin_dashboard,home_view

urlpatterns = [
    path('', home_view, name='home'),
    path('customer/dashboard/', customer_dashboard, name='customer_dashboard'),
    path('owner/dashboard/', owner_dashboard, name='owner_dashboard'),
    path('admin/dashboard/', admin_dashboard, name='admin_dashboard'),
]