from decimal import Decimal

from django.contrib import admin
from django.test import TestCase
from django.urls import reverse

from .admin import ProductAdmin
from .models import Product


class ProductModelAndAdminTests(TestCase):
    """Tests for the Product model and admin configuration."""

    def test_product_str_and_ordering(self):
        bananas = Product.objects.create(name='Bananas', price=Decimal('1.49'), stock=20)
        apples = Product.objects.create(name='Apples', price=Decimal('2.99'), stock=0)
        self.assertEqual(str(apples), 'Apples')
        self.assertEqual(list(Product.objects.all()), [apples, bananas])

    def test_product_registered_in_admin_with_editable_stock(self):
        self.assertIn(Product, admin.site._registry)
        model_admin = admin.site._registry[Product]
        self.assertIsInstance(model_admin, ProductAdmin)
        self.assertEqual(model_admin.list_display, ('name', 'price', 'stock'))
        self.assertEqual(model_admin.list_editable, ('stock',))


class StorefrontRouteTests(TestCase):
    """Tests for storefront views and PRD URL routes."""

    def test_home_empty_state(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No products are available yet.')

    def test_home_and_products_display_store_items(self):
        Product.objects.create(name='Whole Milk', price=Decimal('3.50'), stock=12)
        Product.objects.create(name='Sourdough Bread', price=Decimal('4.25'), stock=0)

        for route_name in ('home', 'products'):
            response = self.client.get(reverse(route_name))
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, 'Whole Milk')
            self.assertContains(response, '$3.50')
            self.assertContains(response, '12 in stock')
            self.assertContains(response, 'Sourdough Bread')
            self.assertContains(response, 'Out of stock')

    def test_static_pages_and_unslashed_urls(self):
        for path in ('/about', '/contact', '/products', '/shopping-cart'):
            slashed_response = self.client.get(f'{path}/')
            self.assertEqual(slashed_response.status_code, 200)

            redirected = self.client.get(path, follow=True)
            self.assertEqual(redirected.status_code, 200)

    def test_admin_route_available(self):
        response = self.client.get('/admin/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/admin/login/', response['Location'])
