"""
URL configuration for farm_marketplace project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from django.contrib.auth import views as auth_views
from orders import views as order_views
from accounts import views as account_views
from products import views as product_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('products.urls')),
    
    path('edit-product/<int:product_id>/', product_views.edit_product, name='edit_product'),
    path('delete-product/<int:product_id>/', product_views.delete_product, name='delete_product'),
    
    path('orders/', include('orders.urls')),
    path('accounts/', include('accounts.urls')),

    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),

    path('my-orders/', order_views.my_order, name='my_orders'),

    path('register/', account_views.register, name='register'),
    path('accounts/', include('accounts.urls')),
    path('', include('cart.urls')),
    path('', include('orders.urls')),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
