from django import forms
from django.contrib.auth.forms import UserCreationForm  
from .models import Landlord, Rentals

class LandlordSignupForm(UserCreationForm):
    class Meta:
        model = Landlord
        fields = ['username', 'email', 'phone_number', 'password1', 'password2']

class RentalForm(forms.ModelForm):
    class Meta:
        model = Rentals
        fields = ['title', 'property', 'description', 'price', 'status', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Cozy Apartment in Makati'}),
            'property': forms.TextInput(attrs={'placeholder': 'Apartment 11'}),
            'description': forms.Textarea(attrs={'placeholder': 'Include size, rooms, amenities...'}),
            'price': forms.NumberInput(attrs={'placeholder': '10000'}),
            'status': forms.Select(),
            'image': forms.ClearableFileInput(),
        }