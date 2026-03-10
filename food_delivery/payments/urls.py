from django.urls import path
from .views import (
    select_payment_method,
    process_payment,
    upi_payment,
    card_payment,
    payment_success,
    payment_failed,
)

urlpatterns = [
    path('select/<int:order_id>/', select_payment_method, name='select_payment_method'),
    path('process/<int:order_id>/', process_payment, name='process_payment'),
    path('upi/<int:payment_id>/', upi_payment, name='upi_payment'),
    path('card/<int:payment_id>/', card_payment, name='card_payment'),
    path('success/<int:payment_id>/', payment_success, name='payment_success'),
    path('failed/<int:payment_id>/', payment_failed, name='payment_failed'),
]
