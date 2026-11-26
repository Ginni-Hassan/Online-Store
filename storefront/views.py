from django.contrib import messages
from django.shortcuts import redirect, render

from storefront.forms import ContactMessageForm


PRODUCTS = [
    {
        "name": "Everyday Tote",
        "category": "Accessories",
        "price": "28.00",
        "color": "sand",
        "image": "images/everyday-tote.svg",
    },
    {
        "name": "Ceramic Pour-over",
        "category": "Home & Living",
        "price": "36.00",
        "color": "sage",
        "image": "images/ceramic-pour-over.svg",
    },
    {
        "name": "Weekend Knit",
        "category": "Clothing",
        "price": "64.00",
        "color": "rose",
        "image": "images/weekend-knit.svg",
    },
    {
        "name": "Desk Companion",
        "category": "Home & Living",
        "price": "22.00",
        "color": "blue",
        "image": "images/desk-companion.svg",
    },
    {
        "name": "Market Basket",
        "category": "Accessories",
        "price": "42.00",
        "color": "clay",
        "image": "images/market-basket.svg",
    },
    {
        "name": "Soft Cotton Tee",
        "category": "Clothing",
        "price": "32.00",
        "color": "lavender",
        "image": "images/soft-cotton-tee.svg",
    },
]


def home(request):
    return render(request, "index.html", {"featured_products": PRODUCTS[:3]})


def store(request):
    return render(request, "store.html", {"products": PRODUCTS})


def about(request):
    return render(request, "about.html")


def contact(request):
    form = ContactMessageForm(
        request.POST if request.method == "POST" else None
    )
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Thanks for reaching out. Your message has been received.")
        return redirect("contact")
    return render(request, "contact.html", {"form": form})
