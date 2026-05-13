
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.db import models
from accounts.models import User

class Product(models.Model):
    farmer = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)  
    quantity = models.IntegerField()
    created_at = models.DateTimeField(default=timezone.now)

    image = models.ImageField(upload_to='products/', null=True, blank=True)

    def __str__(self):
        return self.name
