

from django.contrib import admin
from .models import Product
from django.contrib import admin
from django.contrib import messages
from django.contrib.auth.admin import UserAdmin
from .models import User


from django.core.exceptions import ValidationError




# Define a custom UserAdmin
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'user_type', 'is_staff']

admin.site.register(User, CustomUserAdmin)

class ProductAdmin(admin.ModelAdmin):
     list_display = ['name', 'price', 'stock']
     def save_model(self, request, obj, form, change):

        # Allow superusers
        if not request.user.is_superuser:
            if not hasattr(request.user, 'user_type') or request.user.user_type != 'farmer':
                self.message_user(
                    request,
                    "Only farmers can create products",
                    level=messages.ERROR
                )
                return

        obj.farmer = request.user
        super().save_model(request, obj, form, change)


admin.site.register(Product, ProductAdmin)
     

