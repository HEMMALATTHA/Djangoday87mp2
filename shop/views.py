from django.shortcuts import render

# Create your views here.
# shop/views.py
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.contrib.auth.decorators import login_required
from django.conf import settings
from .models import Order
from .forms import ContactForm
import uuid

@login_required
def place_order(request):
    # Example: Simulate placing an order
    order_id = str(uuid.uuid4())[:8].upper()
    total_amount = 1999.99
    order = Order.objects.create(
        user=request.user,
        order_id=order_id,
        total_amount=total_amount
    )

    # Send confirmation email
    subject = f"Order Confirmation - {order.order_id}"
    message = (
        f"Hi {request.user.username},\n\n"
        f"Thank you for your order!\n"
        f"Order ID: {order.order_id}\n"
        f"Total Amount: ₹{order.total_amount}\n\n"
        "We will notify you when your order ships."
    )
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [request.user.email])

    return render(request, "shop/order_success.html", {"order": order})


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            # Send email to admin
            send_mail(
                f"Customer Query from {name}",
                f"Email: {email}\n\nMessage:\n{message}",
                settings.DEFAULT_FROM_EMAIL,
                [settings.DEFAULT_FROM_EMAIL]
            )
            return render(request, "shop/contact_success.html", {"name": name})
    else:
        form = ContactForm()
    return render(request, "shop/contact.html", {"form": form})
