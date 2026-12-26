from django.db import models
from django.conf import settings
from hotels.models import Room


class Booking(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookings')
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='bookings')
    hotel = models.ForeignKey('hotels.Hotels', on_delete=models.CASCADE, related_name='bookings')
    checkin_date = models.DateField()
    checkout_date = models.DateField()
    guest_count = models.IntegerField(default=1)
    total_price = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Confirmed')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking #{self.id} - {self.user.username} - {self.room.room_name}"

    @property
    def nights(self):
        return (self.checkout_date - self.checkin_date).days
