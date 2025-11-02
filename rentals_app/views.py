from django.shortcuts import render, redirect, get_object_or_404
from .models import Landlord, Payments, Rentals, Applications, Tenants
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import LandlordSignupForm, RentalForm
from django.db.models import Sum
from django.db.models import Q

def home(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    user_id = request.user.id
    rentals_amount = Rentals.objects.filter(landlord_id=user_id).count()
    applications = {
        'status' : {
                'pending': Applications.objects.filter(status='pending').filter(rental__landlord__id=user_id).count(),
                'approved': Applications.objects.filter(status='approved').filter(rental__landlord__id=user_id).count() 
            },
        'recent_applications': Applications.objects.filter(rental__landlord__id=user_id).order_by('-application_id')[:5]
    }
    monthly_income = Rentals.objects.filter(landlord_id = user_id).filter(status='occupied').aggregate(total_amount=Sum('price'))
    
    return render(request, 'home.html', {'rentals_amount': rentals_amount, 'applications': applications, 'monthly_income': monthly_income})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid email or password')
    return render(request, 'index.html')


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = LandlordSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created succesfully')
            return redirect('home')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = LandlordSignupForm()
    
    return render(request, 'signup.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def rentals(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    query = request.GET.get('query', '')
    status = request.GET.get('status', '')
        
    rentals = Rentals.objects.filter(landlord_id=request.user.id)

    if query:
        rentals = rentals.filter(property__icontains=query)
    if status:
        rentals = rentals.filter(status=status)

    context = {
        'rentals': rentals,
        'query': query,
        'status': status
    }

    return render(request, 'rentals.html', context)

def add_rental(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    if request.method == 'POST':
        form = RentalForm(request.POST, request.FILES)
        if form.is_valid():
            rental = form.save(commit=False)
            rental.landlord = request.user
            rental.save()
            return redirect('rentals')
    else:
        form = RentalForm()

    return render(request, 'add_rental.html', {'form': form})

def edit_rental(request, rental_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    rental = get_object_or_404(Rentals, rental_id=rental_id, landlord=request.user)

    if request.method == 'POST':
        form = RentalForm(request.POST, request.FILES, instance=rental)
        if form.is_valid():
            rental = form.save(commit=False)
            rental.landlord = request.user
            rental.save()
            return redirect('rentals')
    else:
        form = RentalForm(instance=rental)
    return render(request, 'edit_rental.html', {'form': form})

def delete_rental(request, rental_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    rental = Rentals.objects.get(rental_id=rental_id)
    rental.delete()

    return redirect('rentals')

def applications_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    query = request.GET.get('query', '')
    status = request.GET.get('status', '')
   
    applications = Applications.objects.filter(rental__landlord_id=request.user.id)

    if query:
        applications = applications.filter(
            Q(rental__property__icontains=query) | 
            Q(tenant__name__icontains=query)
        )
    if status:
        applications = applications.filter(status=status)

    context = {
        'applications': applications,
        'query': query,
        'status': status
    }

    return render(request, 'applications.html', context)

def view_application(request, application_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    application = get_object_or_404(Applications, application_id=application_id)

    return render(request, 'view_application.html', {'app': application})

def update_application_status(request, application_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    application = get_object_or_404(Applications, application_id=application_id)
    rental = application.rental
    if request.method == 'POST':
        if request.POST['action'] == 'approve':
            application.status = 'approved'
            rental.status = 'occupied'
        elif request.POST['action'] == 'reject':
            application.status = 'rejected'

        application.save()
        rental.save()
    return redirect('applications')

def undo_approval(request, application_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    application = get_object_or_404(Applications, application_id=application_id)
    rental = application.rental
    application.status = 'pending'
    rental.status = 'available'
    application.save()
    rental.save()
    return redirect('applications')

