from django.shortcuts import redirect, render
from .models import Product
from django.contrib.auth.decorators import login_required
from orders.models import Order
from django.shortcuts import get_object_or_404
from django.db.models import Sum, F


def product_list(request):
    products = Product.objects.all()
    from django.shortcuts import render
from .models import Product


def product_list(request):

    products = Product.objects.all()

    # 🔍 Search
    query = request.GET.get('q')

    if query:
        products = products.filter(name__icontains=query)

    return render(request, 'products/products_list.html', {
        'products': products
    })



def place_order(request, product_id):
    product = Product.objects.get(id=product_id)
    if request.user.is_authenticated and request.user.user_type != 'buyer':
     return redirect('product_list')


    if request.user.user_type != 'buyer':
        return redirect('product_list')

    Order.objects.create(
        buyer=request.user,
        product=product,
        quantity=1
    )

    print("ORDER CREATED SUCCESSFULLY")  #  DEBUG

    return redirect('product_list')

def farmer_dashboard(request):
    return render(request, 'products/farmer_dashboard.html')

@login_required
def farmer_dashboard(request):
    if request.user.user_type != 'farmer':
        return redirect('product_list')

    products = Product.objects.filter(farmer=request.user)
    orders = Order.objects.filter(product__farmer=request.user)

    # ✅ Only count delivered orders for earnings
    delivered_orders = orders.filter(status='delivered')

    # ✅ Total earnings
    total_earnings = sum(
        order.quantity * order.product.price
        for order in delivered_orders
    )

    return render(request, 'products/farmer_dashboard.html', {
        'products': products,
        'orders': orders,
        'total_earnings': total_earnings
    })


@login_required
def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id, farmer=request.user)

    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        product.price = request.POST.get('price')
        product.quantity = request.POST.get('quantity')
        product.save()

        return redirect('farmer_dashboard')

    return render(request, 'products/edit_product.html', {'product': product})

@login_required
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id, farmer=request.user)

    product.delete()
    return redirect('farmer_dashboard')  
