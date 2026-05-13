from urllib import request

from django.shortcuts import render
from django.shortcuts import get_object_or_404,redirect
from .models import Order
from products.models import Product
from django.shortcuts import redirect, render
from .models import Order
from products.models import Product
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.contrib import messages

from cart.models import CartItem

@login_required
def place_order(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    quantity = int(request.POST.get('quantity', 1))

    # 🚫 Basic validation
    if quantity <= 0:
        messages.error(request, "Invalid quantity")
        return redirect('product_list')

    # 🔐 CRITICAL: Atomic transaction
    with transaction.atomic():
        # Lock the row (prevents race conditions)
        product = Product.objects.select_for_update().get(id=product_id)

        if product.stock < quantity:
            messages.error(request, "Not enough stock available")
            return redirect('product_list')

        # ✅ Reduce stock safely
        product.stock -= quantity
        product.save()

        # ✅ Create order
        Order.objects.create(
            buyer=request.user,
            product=product,
            quantity=quantity
        )


    messages.success(request, "Order placed successfully!")
    return redirect('my_orders')

def checkout(request):
    return render(request, 'orders/checkout.html', )

def farmer_dashboard(request):
    return render(request, 'orders/farmer_dashboard.html')


@login_required
def my_order(request):
    orders = Order.objects.filter(buyer=request.user)
    return render(request, 'orders/my_order.html', {'orders': orders})
    
@login_required
def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id, product__farmer=request.user)

    if request.method == 'POST':
        new_status = request.POST.get('status')
        order.status = new_status
        order.save()

    return redirect('farmer_dashboard')



@login_required
def checkout(request):

    cart_items = CartItem.objects.filter(buyer=request.user)

    total = sum(item.total_price() for item in cart_items)

    if request.method == 'POST':

        for item in cart_items:

            Order.objects.create(
                buyer=request.user,
                product=item.product,
                quantity=item.quantity,
                status='Pending'
            )

        # clear cart
        cart_items.delete()

        return render(request, 'orders/payment_success.html', {
            'total': total
        })

    return render(request, 'orders/checkout.html', {
        'cart_items': cart_items,
        'total': total
    })