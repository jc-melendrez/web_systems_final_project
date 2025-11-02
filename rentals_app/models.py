from django.db import models
from django.contrib.auth.models import AbstractUser

class Landlord(AbstractUser):
    phone_number = models.CharField(max_length=100)
    class Meta:
        db_table = 'landlords'

class Tenants(models.Model):
    class Status(models.TextChoices):
        ACTIVE = 'active', 'Active'
        INACTIVE = 'inactive', 'Inactive'

    tenant_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=100)
    password = models.CharField(max_length=255)
    status = models.CharField(max_length=100, choices=Status.choices, default=Status.ACTIVE)

    class Meta:
        db_table = 'tenants'

class Rentals(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'available', 'Available'
        BOOKED = 'booked', 'Booked'
        OCCUPIED = 'occupied', 'Occupied'

    rental_id = models.AutoField(primary_key=True)
    landlord = models.ForeignKey(Landlord, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    property = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.AVAILABLE)
    date = models.DateTimeField(auto_now_add=True)
    class Meta:
        db_table = 'rentals'

class Applications(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        APPROVED = 'approved', 'Approved'
        REJECTED = 'rejected', 'Rejected'

    application_id = models.AutoField(primary_key=True)
    tenant = models.ForeignKey(Tenants, on_delete=models.CASCADE)
    rental = models.ForeignKey(Rentals, on_delete=models.CASCADE)
    message = models.TextField()
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'applications'

class Payments(models.Model):
    payment_id = models.AutoField(primary_key=True)
    tenant = models.ForeignKey(Tenants, on_delete=models.CASCADE)
    rent_amount = models.IntegerField()
    amount_paid = models.IntegerField()
    balance_due = models.IntegerField()

    class Meta:
        db_table = 'payments'