import random 
from datetime import timedelta
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from .models import EmailOTP

def generate_otp():
    return str(random.randint(100000,999999))

def send_otp_email(user):
    # Invalidate old OTPs
    EmailOTP.objects.filter(user=user, is_used=False).update(is_used=True)

    otp_code = generate_otp()

    EmailOTP.objects.create(
        user=user,
        otp=otp_code,
        expires_at=timezone.now() + timedelta(minutes=5)
    )

    send_mail(
        subject="FOODY Email Verification OTP",
        message=f"""
Hi {user.username},

Your OTP for FOODY email verification is:

{otp_code}

This OTP is valid for 5 minutes.
""",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
    )