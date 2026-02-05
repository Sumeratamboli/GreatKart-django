from django.contrib import admin
from .models import Product


class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'product_name',
        'slug',
        'description',
        'price',
        'stock',
        'is_available',
        'category',
        'image',
        'created_date',
        'modified_date',
    )
    prepopulated_fields = {'slug': ('product_name',)}


admin.site.register(Product, ProductAdmin)
