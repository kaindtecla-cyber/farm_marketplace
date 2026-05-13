from django.db import models
from accounts.models import User
from products.models import Product

class CartItem(models.Model):

    buyer = models.ForeignKey(User, on_delete=models.CASCADE)

    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    quantity = models.IntegerField(default=1)

    def total_price(self):
        return self.quantity * self.product.price

    def __str__(self):
        return self.product.name

