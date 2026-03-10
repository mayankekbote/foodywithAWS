from django import forms
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from .models import Address

User = get_user_model()

class SignUpForm(forms.ModelForm):
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        }),
        min_length=8,
        help_text='Password must be at least 8 characters long.'
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm Password'
        }),
        min_length=8
    )

    class Meta:
        model = User
        fields = ['username', 'email']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Username'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email address'
            }),
        }

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise ValidationError('Username already exists.')
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError('Email already registered.')
        return email

    def clean_password1(self):
        password1 = self.cleaned_data.get('password1')
        if password1:
            # Check for at least one uppercase letter
            if not any(char.isupper() for char in password1):
                raise ValidationError('Password must contain at least one uppercase letter.')
            # Check for at least one number
            if not any(char.isdigit() for char in password1):
                raise ValidationError('Password must contain at least one number.')
        return password1

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')

        if password1 and password2:
            if password1 != password2:
                raise ValidationError('Passwords do not match.')

        return cleaned_data


class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ['address_line', 'city', 'pincode']
        widgets = {
            'address_line': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'House no, Street, Area'
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'City'
            }),
            'pincode': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Pincode'
            }),
        }

    def clean_pincode(self):
        pincode = self.cleaned_data.get('pincode')
        if pincode and not pincode.isdigit():
            raise ValidationError('Pincode must contain only numbers.')
        if pincode and len(pincode) != 6:
            raise ValidationError('Pincode must be 6 digits long.')
        return pincode

    def clean_city(self):
        city = self.cleaned_data.get('city')
        if city and not city.replace(' ', '').isalpha():
            raise ValidationError('City name can only contain letters.')
        return city