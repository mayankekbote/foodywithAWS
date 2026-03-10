from django.urls import path,include
from .views import register_restaurant,restaurant_menu,owner_menu_list,add_menu_item,edit_menu_item,delete_menu_item

urlpatterns = [
    path('register/',register_restaurant,name='register_restaurant'),
    path('<int:restaurant_id>/menu',restaurant_menu,name = 'restaurant_menu'),

    path('<int:restaurant_id>/owner/menu/',owner_menu_list,name = 'owner_menu_list'),
    path('<int:restaurant_id>/owner/menu/add/', add_menu_item, name='add_menu_item'),
    path('menu/item/<int:item_id>/edit/', edit_menu_item, name='edit_menu_item'),
    path('menu/item/<int:item_id>/delete/',delete_menu_item,name='delete_menu_item'),
]
