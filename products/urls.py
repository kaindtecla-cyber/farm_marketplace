from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('farmer-dashboard/', views.farmer_dashboard, name='farmer_dashboard'),
    path('edit-product/<int:product_id>/', views.edit_product, name='edit_product'),
    path('delete-product/<int:product_id>/', views.delete_product, name='delete_product'),
    
   ]