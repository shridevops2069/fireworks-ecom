from django.shortcuts import render
from catalog.models import Category, Product
from .models import Banner, Testimonial

def home_page(request):
    banners = Banner.objects.filter(is_active=True)
    categories = Category.objects.filter(parent__isnull=True, is_active=True)[:8]
    season_special = Product.objects.filter(is_active=True).order_by("-created_at")[:8]
    combos = Product.objects.filter(is_active=True, is_combo=True)[:8]
    testimonials = Testimonial.objects.filter(is_active=True)[:6]

    return render(request, "home.html", {
        "banners": banners,
        "categories": categories,
        "season_special": season_special,
        "combos": combos,
        "testimonials": testimonials,
    })
