"""
Common utility functions for the food delivery app
"""

from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from datetime import timedelta

def send_notification_email(subject, message, recipient_email):
    """Send notification email to user"""
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[recipient_email],
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

def calculate_delivery_time(minutes=30):
    """Calculate estimated delivery time"""
    return timezone.now() + timedelta(minutes=minutes)

def get_user_role_display(role):
    """Get display name for user role"""
    roles = {
        'customer': 'Customer',
        'owner': 'Restaurant Owner',
        'admin': 'Administrator'
    }
    return roles.get(role, 'Unknown')

def get_order_status_display(status):
    """Get display name for order status"""
    statuses = {
        'placed': 'Order Placed',
        'accepted': 'Order Accepted',
        'preparing': 'Preparing Your Order',
        'out_for_delivery': 'Out for Delivery',
        'delivered': 'Delivered',
        'cancelled': 'Cancelled'
    }
    return statuses.get(status, 'Unknown')

def get_payment_status_display(status):
    """Get display name for payment status"""
    statuses = {
        'pending': 'Pending',
        'success': 'Successful',
        'failed': 'Failed',
        'refunded': 'Refunded'
    }
    return statuses.get(status, 'Unknown')

def get_payment_method_display(method):
    """Get display name for payment method"""
    methods = {
        'cod': 'Cash on Delivery',
        'upi': 'UPI',
        'card': 'Credit/Debit Card'
    }
    return methods.get(method, 'Unknown')

def format_price(price):
    """Format price with currency"""
    return f"₹{price:.2f}"

def is_restaurant_open(restaurant):
    """Check if restaurant is open"""
    return restaurant.status == 'open'

def get_total_rating_and_orders_for_restaurant(restaurant):
    """Get total orders and average rating for restaurant"""
    from orders.models import Order
    
    total_orders = Order.objects.filter(restaurant=restaurant, status='delivered').count()
    return total_orders
