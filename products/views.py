from django.shortcuts import render

from .models import Product


def _render_catalog(request, template_name):
    """Render a template with all grocery store products ordered by name."""
    products = Product.objects.all()
    return render(request, template_name, {'products': products})


def home(request):
    """Render the PyShop storefront homepage showing all available products."""
    return _render_catalog(request, 'products/home.html')


def product_list(request):
    """Render the products listing page."""
    return _render_catalog(request, 'products/products.html')


def about(request):
    """Render the PyShop about page."""
    return render(request, 'products/about.html')


def contact(request):
    """Render the PyShop contact page."""
    return render(request, 'products/contact.html')


def shopping_cart(request):
    """Render the basic shopping cart placeholder page."""
    return render(request, 'products/shopping_cart.html')
