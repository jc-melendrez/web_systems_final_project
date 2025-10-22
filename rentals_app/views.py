from django.shortcuts import render, redirect
from .models import Landlord
from .models import Rentals
from .models import Applications
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
import hashlib

def home(request):
    num_of_active = Rentals.objects.filter(status='active').count()
    num_of_pending = Applications.objects.filter(status='pending').count()
    return render(request, 'home.html', {'num_of_active': num_of_active, 'num_of_pending': num_of_pending})

def signup(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        phone_number = request.POST['phone_number']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            messages(request, 'Passwords do not match.')
            return redirect('signup')
        
        if Landlord.objects.filter(name=name).exists():
            messages(request, 'Email already in use.')
            return redirect('signup')
        
        hashed = hashlib.md5(password.encode()).hexdigest()

        Landlord.objects.create(
            name = name,
            email = email,
            phone_number = phone_number,
            password = hashed
        )

        messages(request, 'Account successfully created.')
        return redirect('login')
    
    return render(request, 'signup.html')