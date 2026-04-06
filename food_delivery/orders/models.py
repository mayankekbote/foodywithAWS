from django.db import models
from accounts.models import User,Address
from restaurants.models import Restaurant,MenuItem

# Create your models here.

class Order(models.Model):
    STATUS_CHOICES = (
        ('placed','Placed'),
        ('accepted','Accepted'),
        ('preparing','Preparing'),
        ('out_for_delivery','Out of Delivery'),
        ('delivered','Delivered'),
        ('cancelled','Cancelled'),
    )

    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='orders')
    restaurant = models.ForeignKey(Restaurant,on_delete=models.CASCADE)
    address = models.ForeignKey(Address,on_delete=models.SET_NULL,null=True)
    status = models.CharField(max_length=50,choices=STATUS_CHOICES,default='placed')
    total_amount = models.DecimalField(max_digits=10,decimal_places=2)
    invoice_pdf = models.FileField(upload_to='invoices/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id}"
    

class OrderItem(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name='items')
    menu_item = models.ForeignKey(MenuItem,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=8,decimal_places=2)

    def __str__(self):
        return f"{self.menu_item} x {self.quantity}"
    
    def subtotal(self):
        return self.quantity * self.price
    

    