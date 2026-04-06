from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.decorators import role_required
from cart.models import Cart
from accounts.models import Address
from .models import Order, OrderItem
from restaurants.models import Restaurant


@role_required(['customer'])
def place_order(request):
    cart = getattr(request.user, 'cart', None)

    # 🔴 Check if cart exists and has items
    if not cart or not cart.items.exists():
        messages.error(request, "Your cart is empty.")
        return redirect('view_cart')

    # 🔴 Get address safely
    address_id = request.POST.get('address')
    address = get_object_or_404(Address, id=address_id, user=request.user)

    # 🔴 Get restaurant safely
    restaurant = cart.restaurant

    if not restaurant:
        first_item = cart.items.first()

        if not first_item:
            messages.error(request, "Cart has no valid items.")
            return redirect('view_cart')

        restaurant = first_item.menu_item.restaurant

    if not restaurant:
        messages.error(request, "Cart does not have a valid restaurant.")
        return redirect('view_cart')

    # 🔴 Calculate total
    total_amount = sum(item.subtotal() for item in cart.items.all())

    # 🔴 Create order
    order = Order.objects.create(
        user=request.user,
        restaurant=restaurant,
        address=address,
        total_amount=total_amount,
        status='placed'
    )

    # 🔴 Create order items
    for item in cart.items.all():
        OrderItem.objects.create(
            order=order,
            menu_item=item.menu_item,
            quantity=item.quantity,
            price=item.menu_item.price
        )

    # 🔴 Clear cart
    cart.items.all().delete()
    cart.restaurant = None
    cart.save()

    return redirect('select_payment_method', order_id=order.id)

@role_required(['customer'])
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'payments/payment_success.html', {'order': order})

@role_required(['customer'])
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/order_history.html', {'orders': orders})

@role_required(['customer'])
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})

@role_required(['owner'])
def owner_orders(request):
    restaurants = Restaurant.objects.filter(owner=request.user)
    orders = Order.objects.filter(restaurant__in=restaurants).order_by('-created_at')
    return render(request, 'orders/owner_orders.html', {'orders': orders})

@role_required(['owner'])
def owner_order_detail(request, order_id):
    restaurants = Restaurant.objects.filter(owner=request.user)
    order = get_object_or_404(Order, id=order_id, restaurant__in=restaurants)
    return render(request, 'orders/owner_order_detail.html', {'order': order})

@role_required(['owner'])
def update_order_status(request, order_id):
    if request.method == 'POST':
        restaurants = Restaurant.objects.filter(owner=request.user)
        order = get_object_or_404(Order, id=order_id, restaurant__in=restaurants)
        status = request.POST.get('status')
        if status in dict(Order.STATUS_CHOICES):
            order.status = status
            order.save()
            messages.success(request, f"Order status updated to {order.get_status_display()}")
        return redirect('owner_order_detail', order_id=order.id)
    return redirect('owner_orders')