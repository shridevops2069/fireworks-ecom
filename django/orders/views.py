from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils.crypto import get_random_string
from decimal import Decimal

from cart.cart import Cart
from .models import Order, OrderItem

def _generate_order_number():
    return get_random_string(10).upper()

@login_required
def checkout(request):
    cart = Cart(request)
    if len(cart) == 0:
        return redirect("cart:cart_detail")

    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        city = request.POST.get("city")
        state = request.POST.get("state")
        pincode = request.POST.get("pincode")
        payment_method = request.POST.get("payment_method", "COD")

        subtotal = cart.get_total_price()
        shipping_amount = Decimal("0")
        if subtotal < Decimal("5000"):
            shipping_amount = Decimal("200")
        grand_total = subtotal + shipping_amount

        order = Order.objects.create(
            user=request.user,
            order_number=_generate_order_number(),
            subtotal=subtotal,
            shipping_amount=shipping_amount,
            grand_total=grand_total,
            name=name,
            phone=phone,
            address_line=address,
            city=city,
            state=state,
            pincode=pincode,
            payment_method=payment_method,
        )

        for item in cart:
            OrderItem.objects.create(
                order=order,
                product=item["product"],
                price=item["product"].sale_price,
                quantity=item["quantity"],
                line_total=item["total_price"],
            )
            item["product"].stock_qty -= item["quantity"]
            item["product"].save()

        cart.clear()
        return render(request, "orders/thank_you.html", {"order": order})

    return render(request, "orders/checkout.html", {"cart": cart})
