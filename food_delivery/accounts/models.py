from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.utils import timezone
from datetime import timedelta

# Create your models here.
class User(AbstractUser):
    ROLE_CHOICES = (
        ('customer', 'Customer'),
        ('owner','Restaurant Owner'),
        ('admin','Admin'),
    )

    role = models.CharField(max_length=50,choices=ROLE_CHOICES,default='customer')

    def __str__(self):
        return self.username

class Address(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='addresses')
    address_line = models.TextField()
    city = models.CharField(max_length=50)
    pincode = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.city}-{self.pincode}"
    
    
class EmailOTP(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)

    def is_expired(self):
        return timezone.now() > self.expires_at

    def __str__(self):
        return f"OTP for {self.user.email}"