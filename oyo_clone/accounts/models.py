from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class CustomUser(AbstractUser):
    role = models.CharField(max_length=20,default='customer')
    phone_number =models.CharField(max_length=15,blank=True,null=True)
    

    def __str__(self):
        return self.username
