from django.urls import path,include
from .views import add_to_cart,remove_cart_item,view_cart,update_cart_item,clear_cart

urlpatterns = [
    path('',view_cart,name='view_cart'),
    path('add/<int:item_id>/',add_to_cart,name='add_to_cart'),
    path('remove/<int:item_id>/',remove_cart_item,name='remove_cart_item'),
    path('update/<int:item_id>/',update_cart_item,name='update_cart_item'),
    path('clear/',clear_cart,name='clear_cart'),
]