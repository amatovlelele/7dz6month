from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ADMIN = 'admin'
    WAITER = 'waiter'
    GUEST = 'guest'
    
    ROLE_CHOICES = [
        (ADMIN, 'Admin'),
        (WAITER, 'Waiter'),
        (GUEST, 'Guest'),
    ]
    
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default=GUEST)

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    table_number = models.IntegerField()
    booking_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Столик {self.table_number} - {self.user.username}"