from django.shortcuts import render,redirect,get_object_or_404
from django.http import JsonResponse
from accounts.decorators import role_required
from restaurants.models import MenuItem
from .models import Cart,CartItem

# Create your views here.

@role_required(['customer'])
def add_to_cart(request,item_id):
    menu_item = get_object_or_404(MenuItem,id=item_id,is_available=True)
    restaurant = menu_item.restaurant

    cart,created = Cart.objects.get_or_create(
        user = request.user,
        defaults={'restaurant' : restaurant}
    )

    if cart.restaurant and cart.restaurant != restaurant:
        cart.items.all().delete()
        cart.restaurant = restaurant
        cart.save()
    
    cart_item , created = CartItem.objects.get_or_create(
        cart = cart,
        menu_item = menu_item
    )

    if not created:
        cart_item.quantity += 1
    cart_item.save()

    return redirect('view_cart')


@role_required(['customer'])
def view_cart(request):
    cart = getattr(request.user,'cart',None)
    return render(request,'cart/cart.html',{'cart':cart})


@role_required(['customer'])
def remove_cart_item(request,item_id):
    cart_item = get_object_or_404(
        CartItem,
        id = item_id,
        cart__user = request.user
    )

    cart_item.delete()
    return redirect('view_cart')


@role_required(['customer'])
def update_cart_item(request, item_id):
    """Update quantity of a cart item"""
    cart_item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )
    
    if request.method == 'POST':
        quantity = request.POST.get('quantity', 1)
        try:
            quantity = int(quantity)
            if quantity <= 0:
                cart_item.delete()
            else:
                cart_item.quantity = quantity
                cart_item.save()
        except ValueError:
            pass
    
    return redirect('view_cart')


@role_required(['customer'])
def clear_cart(request):
    """Clear all items from cart"""
    try:
        cart = getattr(request.user, 'cart', None)
        if cart:
            cart.items.all().delete()
            cart.restaurant = None
            cart.save()
    except:
        pass
    
    return redirect('view_cart')