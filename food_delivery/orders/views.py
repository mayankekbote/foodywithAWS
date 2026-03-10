from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from accounts.decorators import role_required
from cart.models import Cart
from accounts.models import Address
from .models import Order,OrderItem
from restaurants.models import Restaurant

# Create your views here.

@role_required(['customer'])
def place_order(request):
    cart = getattr(request.user,'cart',None)

    if not cart or not cart.items.exists():
        return redirect('view_cart')
    
    address_id = request.POST.get('address')
    address = get_object_or_404(Address,id=address_id,user=request.user)
    
    # Get restaurant from cart or from cart items
    restaurant = cart.restaurant
    if not restaurant and cart.items.exists():
        restaurant = cart.items.first().menu_item.restaurant
    
    if not restaurant:
        messages.error(request, 'Cart does not have a valid restaurant.')
        return redirect('view_cart')
    
    total_amount = sum(item.subtotal() for item in cart.items.all())

    order = Order.objects.create(
        user = request.user,
        restaurant = restaurant,
        address = address,
        total_amount = total_amount,
        status = 'placed'   
    )

    for item in cart.items.all():
        OrderItem.objects.create(
            order = order,
            menu_item = item.menu_item,
            quantity = item.quantity,
            price = item.menu_item.price
        )

    cart.items.all().delete()
    cart.restaurant = None
    cart.save()

    return redirect('select_payment_method', order_id = order.id)


@role_required(['customer'])
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/order_success.html', {'order': order})


@role_required(['customer'])
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/order_history.html', {'orders': orders})


@role_required(['customer'])
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


# Owner views
@role_required(['owner'])
def owner_orders(request):
    """View all orders for the owner's restaurants"""
    restaurants = Restaurant.objects.filter(owner=request.user)
    orders = Order.objects.filter(restaurant__in=restaurants).order_by('-created_at')
    
    # Filter by status if provided
    status_filter = request.GET.get('status', '')
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    return render(request, 'orders/owner_orders.html', {
        'orders': orders,
        'status_filter': status_filter
    })


@role_required(['owner'])
def owner_order_detail(request, order_id):
    """View order details for owners"""
    order = get_object_or_404(Order, id=order_id)
    
    # Check if order belongs to owner's restaurant
    if order.restaurant.owner != request.user:
        messages.error(request, 'Unauthorized access.')
        return redirect('owner_orders')
    
    return render(request, 'orders/owner_order_detail.html', {'order': order})


@role_required(['owner'])
def update_order_status(request, order_id):
    """Update order status"""
    order = get_object_or_404(Order, id=order_id)
    
    # Check if order belongs to owner's restaurant
    if order.restaurant.owner != request.user:
        messages.error(request, 'Unauthorized access.')
        return redirect('owner_orders')
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        valid_statuses = ['accepted', 'preparing', 'out_for_delivery', 'delivered', 'cancelled']
        
        if new_status not in valid_statuses:
            messages.error(request, 'Invalid status.')
            return redirect('owner_order_detail', order_id=order.id)
        
        # Check if transition is valid
        current_status = order.status
        
        # Status workflow validation
        status_workflow = {
            'placed': ['accepted', 'cancelled'],
            'accepted': ['preparing', 'cancelled'],
            'preparing': ['out_for_delivery'],
            'out_for_delivery': ['delivered'],
            'delivered': [],
            'cancelled': []
        }
        
        if new_status not in status_workflow.get(current_status, []):
            messages.error(request, f'Cannot change status from {current_status} to {new_status}.')
            return redirect('owner_order_detail', order_id=order.id)
        
        order.status = new_status
        order.save()
        
        messages.success(request, f'Order status updated to {new_status}.')
        return redirect('owner_order_detail', order_id=order.id)
    
    return render(request, 'orders/update_order_status.html', {'order': order})