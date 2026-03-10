from django.db import models
from accounts.models import User
# Create your models here.

class Restaurant(models.Model):
    STATUS = (
        ('open','Open'),
        ('closed','Closed'),
    )

    name = models.CharField(max_length=100)
    owner = models.ForeignKey(User,on_delete=models.CASCADE,related_name='restaurants')
    address = models.TextField()
    status = models.CharField(max_length=10,choices=STATUS,default='open')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

class MenuItem(models.Model):
    CATEGORY = (
        ('starter','Starter'),
        ('main','Main'),
        ('desert','Desert'),
        ('drink','Drink'),
    )

    restaurant = models.ForeignKey(Restaurant,on_delete=models.CASCADE,related_name='menu_items')
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=10,choices=CATEGORY)
    price = models.DecimalField(max_digits=8,decimal_places=2)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    

    
