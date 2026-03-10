# Food Delivery App - Django

A complete food delivery web application built with Django, featuring user authentication, restaurant management, cart functionality, order processing, and payment integration.

## Features

### User Management
- User registration with email verification via OTP
- Role-based access control (Customer, Restaurant Owner, Admin)
- Address management for delivery
- User authentication and logout

### Restaurant Management
- Restaurant owners can register their restaurants
- Menu item management (add, edit, delete)
- Restaurant status management (open/closed)
- View all menu items with availability status

### Customer Features
- Browse restaurants
- Search and filter restaurants
- Add items to cart
- Update cart quantities
- Place orders
- View order history and status
- View payment history
- Manage delivery addresses

### Payment Integration
- Multiple payment methods:
  - Cash on Delivery (COD)
  - UPI Payment
  - Card Payment
- Payment status tracking
- Payment history

### Order Management
- Real-time order status updates
- Order tracking for customers
- Order management for restaurant owners
- Delivery status workflow

### Admin Dashboard
- Manage users, restaurants, and orders
- View payment records
- System statistics

## Technology Stack

- **Backend**: Django 5.2.9
- **Database**: PostgreSQL
- **Frontend**: HTML, CSS, Bootstrap (via templates)
- **Payment**: Custom Payment Gateway Integration
- **Email**: Gmail SMTP

## Prerequisites

- Python 3.8+
- PostgreSQL 10+
- pip (Python package manager)
- Virtual Environment (recommended)

## Installation & Setup

### 1. Clone the Repository

```bash
cd c:\Users\amanv\Desktop\Python\Django\Food_Delivery
```

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate  # On Windows
source venv/bin/activate  # On macOS/Linux
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the project root directory:

```bash
cp .env.example .env
```

Edit `.env` and add your configuration:

```env
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DB_NAME=food_delivery_db
DB_USER=postgres
DB_PASSWORD=admin123
```

### 5. Database Setup

```bash
# Navigate to project directory
cd food_delivery

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

### 6. Create Superuser

```bash
python manage.py createsuperuser
# Follow prompts to create admin account
```

### 7. Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Project Structure

```
food_delivery/
├── accounts/              # User authentication & management
│   ├── migrations/
│   ├── admin.py          # Admin configuration
│   ├── forms.py          # User forms
│   ├── models.py         # User, Address, EmailOTP models
│   ├── views.py          # Auth views
│   ├── urls.py
│   └── utils.py          # OTP generation & email
│
├── restaurants/           # Restaurant management
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py          # Restaurant forms
│   ├── models.py         # Restaurant, MenuItem models
│   ├── views.py
│   └── urls.py
│
├── cart/                  # Shopping cart
│   ├── migrations/
│   ├── admin.py
│   ├── models.py         # Cart, CartItem models
│   ├── views.py
│   └── urls.py
│
├── orders/                # Order management
│   ├── migrations/
│   ├── admin.py
│   ├── models.py         # Order, OrderItem models
│   ├── views.py
│   └── urls.py
│
├── payments/              # Payment processing
│   ├── migrations/
│   ├── admin.py
│   ├── models.py         # Payment model
│   ├── views.py          # Payment gateway views
│   └── urls.py
│
├── core/                  # Dashboard & home
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── views.py          # Dashboard views
│   └── urls.py
│
├── templates/             # HTML templates
│   ├── base.html
│   ├── accounts/
│   ├── cart/
│   ├── core/
│   ├── orders/
│   ├── payments/
│   └── restaurants/
│
├── food_delivery/         # Project settings
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
│
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
└── .env.example          # Environment variables template
```

## User Roles & Access

### Customer
- View restaurants and menu items
- Add items to cart
- Place orders
- Make payments
- View order history and status
- Manage delivery addresses

### Restaurant Owner
- Register restaurant
- Add and manage menu items
- View orders for their restaurant
- Update order status
- Track order progress

### Admin
- Access Django admin panel
- Manage all users, restaurants, and orders
- View payment records
- System management

## API Endpoints

### Authentication
- `POST /accounts/signup/` - User registration
- `POST /accounts/login/` - User login
- `GET /accounts/logout/` - User logout
- `POST /accounts/verify-otp/` - Verify email OTP

### Restaurants
- `GET /restaurants/<id>/menu/` - View restaurant menu
- `POST /restaurants/register/` - Register restaurant
- `GET /restaurants/<id>/owner/menu/` - View owner's menu
- `POST /restaurants/<id>/owner/menu/add/` - Add menu item
- `POST /restaurants/menu/item/<id>/edit/` - Edit menu item
- `DELETE /restaurants/menu/item/<id>/delete/` - Delete menu item

### Cart
- `GET /cart/` - View cart
- `POST /cart/add/<item_id>/` - Add to cart
- `POST /cart/remove/<item_id>/` - Remove from cart
- `POST /cart/update/<item_id>/` - Update quantity
- `GET /cart/clear/` - Clear cart

### Orders
- `POST /orders/place/` - Place order
- `GET /orders/success/<id>/` - Order success page
- `GET /orders/history/` - View order history
- `GET /orders/<id>/` - View order details
- `GET /orders/owner/list/` - Owner's orders
- `POST /orders/owner/<id>/update/` - Update order status

### Payments
- `POST /payments/select/<order_id>/` - Select payment method
- `POST /payments/process/<order_id>/` - Process payment
- `POST /payments/upi/<payment_id>/` - UPI payment
- `POST /payments/card/<payment_id>/` - Card payment
- `GET /payments/success/<payment_id>/` - Payment success
- `GET /payments/failed/<payment_id>/` - Payment failed

### Addresses
- `GET /accounts/addresses/` - List addresses
- `POST /accounts/addresses/add/` - Add address
- `POST /accounts/addresses/<id>/edit/` - Edit address
- `DELETE /accounts/addresses/<id>/delete/` - Delete address

## Email Configuration

The application uses Gmail SMTP for sending emails. To enable email:

1. Create a Gmail account or use an existing one
2. Generate an [App Password](https://myaccount.google.com/apppasswords)
3. Add to `.env`:
   ```
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=your-app-password
   ```

## Testing

```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test accounts
python manage.py test restaurants
python manage.py test cart
python manage.py test orders
```

## Admin Panel

Access Django admin at: `http://127.0.0.1:8000/admin/`

Default credentials: Use the superuser account created during setup.

## Payment Processing

The application includes:
- **Cash on Delivery**: Auto-approved
- **UPI Payment**: Simulated payment gateway
- **Card Payment**: Validates card details

In production, integrate with actual payment gateways like Razorpay, PayPal, or Stripe.

## Security Considerations

- Use strong secret keys in production
- Set DEBUG=False in production
- Use HTTPS in production
- Implement CSRF protection
- Use environment variables for sensitive data
- Regular password updates
- SQL injection prevention (Django ORM protection)

## Troubleshooting

### Email not sending
- Verify Gmail App Password in `.env`
- Check email settings in `settings.py`
- Enable "Less secure app access" if using Gmail

### Database connection error
- Ensure PostgreSQL is running
- Check database credentials in `.env`
- Verify database exists: `createdb food_delivery_db`

### Migration errors
- Run `python manage.py migrate --fake-initial` to fix
- Check database permissions

## Deployment

For production deployment:

1. Set `DEBUG=False` in `settings.py`
2. Update `ALLOWED_HOSTS` with your domain
3. Use environment variables for secrets
4. Enable HTTPS
5. Set up proper logging
6. Use a production database
7. Set up email service
8. Configure static files serving

## Future Enhancements

- Real-time order tracking with WebSockets
- Rating and review system
- Push notifications
- Advanced analytics
- Mobile app integration
- Loyalty program
- Subscription plans
- AI-based recommendations
- Multi-language support

## License

This project is open source and available under the MIT License.

## Support

For issues and questions, please create an issue in the repository or contact the development team.

## Contributors

- Development Team

---

**Last Updated**: February 11, 2026
**Version**: 1.0.0
