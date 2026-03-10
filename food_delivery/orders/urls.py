from django.urls import path
from .views import (
    place_order,
    order_success,
    order_history,
    order_detail,
    owner_orders,
    owner_order_detail,
    update_order_status,
)

urlpatterns = [
    path('place/', place_order, name='place_order'),
    path('success/<int:order_id>/', order_success, name='order_success'),
    path('history/', order_history, name='order_history'),
    path('<int:order_id>/', order_detail, name='order_detail'),
    
    # Owner URLs
    path('owner/list/', owner_orders, name='owner_orders'),
    path('owner/<int:order_id>/', owner_order_detail, name='owner_order_detail'),
    path('owner/<int:order_id>/update/', update_order_status, name='update_order_status'),
]
