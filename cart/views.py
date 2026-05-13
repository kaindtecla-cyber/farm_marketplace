from django.shortcuts import render

from orders.models import Order
from django.shortcuts import render, redirect, get_object_or_404
from .models import CartItem
from products.models import Product
from django.contrib.auth.decorators import login_required

@login_required
def add_to_cart(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    cart_item, created = CartItem.objects.get_or_create(
        buyer=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('view_cart')


@login_required
def view_cart(request):

    cart_items = CartItem.objects.filter(buyer=request.user)

    total = sum(item.total_price() for item in cart_items)

    return render(request, 'cart/view_cart.html', {
        'cart_items': cart_items,
        'total': total
    })

@login_required
def checkout(request):

    cart_items = CartItem.objects.filter(buyer=request.user)

    total = sum(item.total_price() for item in cart_items)

    if request.method == 'POST':

        # Create orders from cart items
        for item in cart_items:

            Order.objects.create(
                buyer=request.user,
                product=item.product,
                quantity=item.quantity,
                status='Pending'
            )

        # Clear cart after checkout
        cart_items.delete()

        return render(request, 'cart/payment_success.html', {
            'total': total
        })

    return render(request, 'cart/checkout.html', {
        'cart_items': cart_items,
        'total': total
    })
