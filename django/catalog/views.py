from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Category, Product

def category_list(request, slug=None):
    category = None
    products = Product.objects.filter(is_active=True)
    if slug and slug != "all":
        category = get_object_or_404(Category, slug=slug, is_active=True)
        products = products.filter(Q(category=category) | Q(category__parent=category))
    query = request.GET.get("q")
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(short_description__icontains=query) |
            Q(sku__icontains=query)
        )
    categories = Category.objects.filter(parent__isnull=True, is_active=True)
    return render(request, "catalog/category_list.html", {
        "category": category,
        "categories": categories,
        "products": products,
        "query": query or "",
    })

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related = Product.objects.filter(category=product.category, is_active=True).exclude(id=product.id)[:4]
    return render(request, "catalog/product_detail.html", {
        "product": product,
        "related": related,
    })
