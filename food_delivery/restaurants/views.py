from django.shortcuts import render,redirect,get_object_or_404
from accounts.decorators import role_required
from .forms import RestaurantForm,MenuItemForm
from .models import Restaurant,MenuItem

# Create your views here.

@role_required(['customer'])
def register_restaurant(request):
    if request.method == "POST":
        form = RestaurantForm(request.POST)
        if form.is_valid():
            restaurant = form.save(commit=False)
            restaurant.owner = request.user
            restaurant.save()

            request.user.role = 'owner'
            request.user.save()

            return redirect('owner_dashboard')
    else:
        form = RestaurantForm()

    return render(request,'restaurants/register_restaurant.html',{'form' : form})


def restaurant_menu(request,restaurant_id):
    restaurant = get_object_or_404(Restaurant,id=restaurant_id)
    menu_items = restaurant.menu_items.filter(is_available = True)

    return render(request,'restaurants/restaurant_menu.html',{
        'restaurant' : restaurant,
        'menu_items' : menu_items
        })


#Start writing views of Menu Item

@role_required(['owner'])
def owner_menu_list(request,restaurant_id):
    restaurant = get_object_or_404(
            Restaurant,
            id=restaurant_id,
            owner = request.user   
    )

    menu_items = restaurant.menu_items.all()

    return render(request,'restaurants/owner_menu_list.html',{
        'restaurant' : restaurant,
        'menu_items' : menu_items
    })




@role_required(['owner'])
def add_menu_item(request,restaurant_id):
    restaurant = get_object_or_404(
        Restaurant,
        id=restaurant_id,
        owner = request.user
    )

    if request.method == 'POST':
        form = MenuItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.restaurant = restaurant
            item.save()
            return redirect('owner_menu_list',restaurant_id=restaurant.id)
    else:
        form = MenuItemForm()
    
    return render(request,'restaurants/menu_item_form.html',{
        'form' : form,
        'restaurant' : restaurant,
        'action' : 'Add'
    })




@role_required(['owner'])
def edit_menu_item(request,item_id):
    item = get_object_or_404(
        MenuItem,
        id = item_id,
        restaurant__owner = request.user
    )

    if request.method == 'POST':
        form = MenuItemForm(request.POST,instance=item)
        if form.is_valid():
            form.save()
            return redirect('owner_menu_list',restaurant_id = item.restaurant.id)
    else:
        form = MenuItemForm(instance=item)
    
    return render(request,'restaurants/menu_item_form.html',{
        'form' : form,
        'restaurant' : item.restaurant,
        'action' : 'Edit'
    })





@role_required(['owner'])
def delete_menu_item(request,item_id):
    item = get_object_or_404(
        MenuItem,
        id = item_id,
        restaurant__owner = request.user
    )

    restaurant_id = item.restaurant.id
    item.delete()

    return redirect('owner_menu_list',restaurant_id=restaurant_id)



