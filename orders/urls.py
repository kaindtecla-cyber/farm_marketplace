from django.urls import path
from . import views

urlpatterns = [
    path('order/<int:product_id>/', views.place_order, name='place_order'),
    path('my-orders/', views.my_order, name='my_orders'),
    path('update-order/<int:order_id>/', views.update_order_status, name='update_order_status'),
    path('checkout/', views.checkout, name='checkout'),
]