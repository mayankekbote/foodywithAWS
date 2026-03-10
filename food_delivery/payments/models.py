from django.db import models
from orders.models import Order 
# Create your models here.


class Payment(models.Model):
    STATUS_CHOICES = (
        ('pending','Pending'),
        ('success','Success'),
        ('failed','Failed'),
        ('refunded','Refunded'),
    )

    METHOD_CHOICES = (
        ('cod','Cash On Delivery'),
        ('upi','UPI'),
        ('card','Card'),
    )

    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name='payment')
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    method = models.CharField(max_length=20,choices=METHOD_CHOICES)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for Order #{self.order.id}"
