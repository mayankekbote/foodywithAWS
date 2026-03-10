from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from restaurants.models import Restaurant, MenuItem
from orders.models import Order, OrderItem
from accounts.models import Address

User = get_user_model()

class Command(BaseCommand):
    help = 'Generate sample data for testing the food delivery app'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')
        
        # Create sample customers
        for i in range(3):
            username = f'customer{i+1}'
            email = f'customer{i+1}@example.com'
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password='TestPassword123',
                    role='customer',
                    is_active=True
                )
                # Add addresses
                Address.objects.create(
                    user=user,
                    address_line=f'{100*i} Main Street, Apartment {i}',
                    city='New York',
                    pincode='100001' + str(i)
                )
                self.stdout.write(self.style.SUCCESS(f'✓ Created customer: {username}'))
        
        # Create sample restaurant owners
        for i in range(2):
            username = f'owner{i+1}'
            email = f'owner{i+1}@example.com'
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password='OwnerPassword123',
                    role='owner',
                    is_active=True
                )
                self.stdout.write(self.style.SUCCESS(f'✓ Created owner: {username}'))
        
        # Create sample restaurants
        owner_users = User.objects.filter(role='owner')
        restaurant_names = [
            'Pizza Palace',
            'Burger Barn',
            'Sushi Supreme',
            'Pasta Paradise',
            'Curry Kitchen',
        ]
        
        for i, owner in enumerate(owner_users):
            if i < len(restaurant_names):
                if not Restaurant.objects.filter(name=restaurant_names[i]).exists():
                    restaurant = Restaurant.objects.create(
                        name=restaurant_names[i],
                        owner=owner,
                        address=f'{50 * (i+1)} Food Lane, {owner.username}',
                        status='open'
                    )
                    self.stdout.write(self.style.SUCCESS(f'✓ Created restaurant: {restaurant_names[i]}'))
                    
                    # Add menu items
                    categories = ['starter', 'main', 'desert', 'drink']
                    items_per_restaurant = 5
                    
                    for j in range(items_per_restaurant):
                        category = categories[j % len(categories)]
                        item_names = {
                            'starter': ['Garlic Bread', 'Spring Rolls', 'Samosas', 'Bruschetta', 'Chicken Wings'],
                            'main': ['Margherita Pizza', 'Cheeseburger', 'Salmon Sushi', 'Carbonara Pasta', 'Butter Chicken'],
                            'desert': ['Chocolate Cake', 'Ice Cream', 'Tiramisu', 'Chocolate Mousse', 'Cheesecake'],
                            'drink': ['Coca Cola', 'Orange Juice', 'Iced Tea', 'Lemonade', 'Smoothie']
                        }
                        
                        item_name = item_names[category][j % len(item_names[category])]
                        
                        if not MenuItem.objects.filter(
                            restaurant=restaurant,
                            name=item_name
                        ).exists():
                            MenuItem.objects.create(
                                restaurant=restaurant,
                                name=item_name,
                                category=category,
                                price=100 + (j * 50),
                                is_available=True
                            )
                    
                    self.stdout.write(self.style.SUCCESS(f'✓ Added {items_per_restaurant} menu items to {restaurant_names[i]}'))
        
        self.stdout.write(self.style.SUCCESS('✅ Sample data created successfully!'))
        self.stdout.write('\nYou can now login with:')
        self.stdout.write('  Customer - username: customer1, password: TestPassword123')
        self.stdout.write('  Owner - username: owner1, password: OwnerPassword123')
