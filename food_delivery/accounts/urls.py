from django.urls import path
from .views import (
    signup_view,
    login_view,
    verify_otp_view,
    resend_otp_view,
    logout_view,
    manage_addresses,
    add_address,
    delete_address,
    edit_address,
)

urlpatterns = [
    path('login/', login_view, name='login'),
    path('signup/', signup_view, name='signup'),
    path('verify-otp/', verify_otp_view, name='verify_otp'),
    path('resend-otp/', resend_otp_view, name='resend_otp'),
    path('logout', logout_view, name='logout'),
    path('addresses/', manage_addresses, name='manage_addresses'),
    path('addresses/add/', add_address, name='add_address'),
    path('addresses/<int:address_id>/edit/', edit_address, name='edit_address'),
    path('addresses/<int:address_id>/delete/', delete_address, name='delete_address'),
]