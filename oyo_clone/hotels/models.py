from django.db import models
from django.conf import settings
# Create your models here.
class City (models.Model):
    name = models.CharField(max_length=100)
    image =models.ImageField(upload_to='cities/',blank=True,null=True)

    def __str__(self):
        return self.name

class Facility(models.Model):
    name = models.CharField(max_length=50)
    icon_class =models.CharField(max_length=50, blank=True,null=True)

    def __str__(self):
        return self.name


class Hotels(models.Model):
    PROPERTY_TYPES = [
        ('Hotel', 'Hotel'),
        ('Apartment', 'Apartment'),
        ('Villa', 'Villa'),
        ('Resort', 'Resort'),
    ]
    name = models.CharField(max_length=200)
    city = models.ForeignKey(City,on_delete=models.CASCADE,related_name='hotels')
    location_name = models.CharField(max_length=100, help_text="e.g. Karol Bagh, Connaught Place", blank=True , null=True)
    address = models.TextField()
    description=models.TextField()
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES, default='Hotel') 
    price_per_night = models.IntegerField(default=999) 
    facilities = models.ManyToManyField(Facility, blank=True) 
    rating = models.FloatField(default=4.0)
    image = models.ImageField(upload_to='hotels/',blank=True,null=True)
    status = models.CharField(max_length=10,default='Active')

    def __str__(self):
        return f"{self.name} - {self.city.name}"




class Room(models.Model):
    hotel = models.ForeignKey(Hotels,on_delete=models.CASCADE,related_name='rooms')
    room_name = models.CharField(max_length=100)
    price = models.IntegerField()
    capacity=models.IntegerField(default=2)
    room_size = models.CharField(max_length=50,default="150 sq.ft")
    bed_type = models.CharField(max_length=50, default='Double Bed')
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='rooms/',blank=True,null=True)
    status= models.CharField(max_length=10,default='Active')

    def __str__(self):
        return f"{self.room_name} ({self.hotel.name})"

class Review(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    hotel =models.ForeignKey(Hotels,on_delete=models.CASCADE,related_name='reviews')
    rating =models.IntegerField(default=5)
    comments = models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.hotel.name}"