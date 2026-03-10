from django import forms
from django.core.exceptions import ValidationError
from .models import Restaurant,MenuItem

class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = ['name','address']
        widgets = {
            'name' : forms.TextInput(attrs={
                'class' : 'form-control',
                'placeholder' : 'Restaurant Name'
            }),
            'address' : forms.Textarea(attrs={
                'class' : 'form-control',
                'placeholder' : 'Restaurant Address',
                'rows' : 3
            }),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name or len(name.strip()) < 3:
            raise ValidationError('Restaurant name must be at least 3 characters long.')
        return name

    def clean_address(self):
        address = self.cleaned_data.get('address')
        if not address or len(address.strip()) < 10:
            raise ValidationError('Address must be at least 10 characters long.')
        return address
    

class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ['name','category','price','is_available']
        widgets = {
            'name' : forms.TextInput(attrs={
                'class' : 'form-control',
                'placeholder' : 'Item Name'
            }),
            'category' : forms.Select(attrs={
                'class' : 'form-control',
            }),
            'price' : forms.NumberInput(attrs={
                'class' : 'form-control',
                'placeholder' : 'Price',
                'step' : '0.01',
                'min' : '0'
            }),
            'is_available' : forms.CheckboxInput(attrs={
                'class' : 'form-check-input'
            })
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name or len(name.strip()) < 2:
            raise ValidationError('Item name must be at least 2 characters long.')
        return name

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price < 0:
            raise ValidationError('Price cannot be negative.')
        if price is not None and price == 0:
            raise ValidationError('Price must be greater than 0.')
        return price



