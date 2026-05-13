

from django.db import models
from accounts.models import User   
from products.models import Product

class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('approved', 'Approved'),
        ('delivered', 'Delivered'),
    ]

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending') 
    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    ordered_at = models.DateTimeField(auto_now_add=True)
   
    def __str__(self):
        return f"Order #{self.id} by {self.buyer.username}"
