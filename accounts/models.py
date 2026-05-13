
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    USER_TYPE_CHOICES = (
        ('farmer', 'Farmer'),
        ('buyer', 'Buyer'),
    )
    user_type = models.CharField(max_length=10, choices=[('farmer','Farmer'),('buyer','Buyer')])
    

    REQUIRED_FIELDS = ['email', 'user_type']
    
    def __str__(self):
        return f"{self.username} ({self.user_type})"