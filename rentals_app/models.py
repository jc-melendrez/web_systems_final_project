from django.db import models

class Landlord(models.Model):
    landlord_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=100)
    password = models.CharField(max_length=100)

    class Meta:
        db_table = 'landlords'
        managed = False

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
        managed = False

class Rentals(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = 'available', 'Available'
        BOOKED = 'booked', 'Booked'
        OCCUPIED = 'occupied', 'Occupied'

    rental_id = models.AutoField(primary_key=True)
    landlord_id = models.ForeignKey(Landlord, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.AVAILABLE)

    class Meta:
        managed = False
        db_table = 'rentals'

class Applications(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        APPROVED = 'approved', 'Approved'
        REJECTED = 'rejected', 'Rejected'

    application_id = models.AutoField(primary_key=True)
    tenant_id = models.ForeignKey(Tenants, on_delete=models.CASCADE)
    rental_id = models.ForeignKey(Rentals, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)

    class Meta:
        db_table = 'applications'
        managed = False