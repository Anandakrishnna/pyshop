from django.contrib import admin

from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin interface for managing grocery products and stock quantities."""

    list_display = ('name', 'price', 'stock')
    list_editable = ('stock',)
    search_fields = ('name',)
