from django.core.paginator import Paginator
from django.db.models import Q, Count, Sum
from django.shortcuts import render,redirect
from django.utils import timezone
from datetime import timedelta
from accounts.decorators import role_required
from restaurants.models import Restaurant
from orders.models import Order
from accounts.models import User
from payments.models import Payment


@role_required(['customer'])
def customer_dashboard(request):
    query = request.GET.get('q','')

    restaurants = Restaurant.objects.filter(status='open')

    if query:
        restaurants = restaurants.filter(
            Q(name__icontains=query) |
            Q(address__icontains=query)
        )

    paginator = Paginator(restaurants, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Get recent orders
    recent_orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]
    
    context = {
        'page_obj': page_obj,
        'query': query,
        'recent_orders': recent_orders,
    }

    return render(request, 'core/customer_dashboard.html', context)


@role_required(['owner'])
def owner_dashboard(request):
    restaurants = Restaurant.objects.filter(owner=request.user)
    
    # Get statistics
    total_orders = Order.objects.filter(restaurant__in=restaurants).count()
    pending_orders = Order.objects.filter(
        restaurant__in=restaurants,
        status__in=['placed', 'accepted', 'preparing', 'out_for_delivery']
    ).count()
    
    # Calculate revenue
    total_revenue = Order.objects.filter(
        restaurant__in=restaurants,
        status__in=['delivered']
    ).aggregate(total=Sum('total_amount'))['total'] or 0
    
    # Recent orders
    recent_orders = Order.objects.filter(restaurant__in=restaurants).order_by('-created_at')[:10]
    
    # Total menu items
    total_menu_items = sum(restaurant.menu_items.count() for restaurant in restaurants)

    context = {
        'restaurants': restaurants,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'total_revenue': total_revenue,
        'total_menu_items': total_menu_items,
        'recent_orders': recent_orders,
    }

    return render(request, 'core/owner_dashboard.html', context)


@role_required(['admin'])
def admin_dashboard(request):
    # System statistics
    total_users = User.objects.count()
    total_customers = User.objects.filter(role='customer').count()
    total_owners = User.objects.filter(role='owner').count()
    
    total_restaurants = Restaurant.objects.count()
    active_restaurants = Restaurant.objects.filter(status='open').count()
    
    total_orders = Order.objects.count()
    total_revenue = Order.objects.filter(status='delivered').aggregate(total=Sum('total_amount'))['total'] or 0
    
    # Payment statistics
    total_payments = Payment.objects.filter(status='success').count()
    payment_revenue = Payment.objects.filter(status='success').aggregate(total=Sum('amount'))['total'] or 0
    
    # Recent orders
    recent_orders = Order.objects.order_by('-created_at')[:10]
    
    # Orders by status
    orders_by_status = Order.objects.values('status').annotate(count=Count('id'))
    
    # Payment methods
    payment_methods = Payment.objects.values('method').annotate(count=Count('id'))
    
    context = {
        'total_users': total_users,
        'total_customers': total_customers,
        'total_owners': total_owners,
        'total_restaurants': total_restaurants,
        'active_restaurants': active_restaurants,
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'total_payments': total_payments,
        'payment_revenue': payment_revenue,
        'recent_orders': recent_orders,
        'orders_by_status': orders_by_status,
        'payment_methods': payment_methods,
    }
    
    return render(request, 'core/admin_dashboard.html', context)


def home_view(request):

    if request.user.is_authenticated:
        if request.user.role == 'customer':
            return redirect('customer_dashboard')
        elif request.user.role == 'owner':
            return redirect('owner_dashboard')
        elif request.user.role == 'admin':
            return redirect('admin_dashboard')

    restaurants = Restaurant.objects.filter(status='open')
    return render(request, 'core/home.html', {
        'restaurants': restaurants
    })

