from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'author', 'category', 'age_rating', 'price', 'stock']
    list_filter = ['category', 'age_rating', 'author', 'created']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    raw_id_fields = ['author']
    date_hierarchy = 'created'
    ordering = ['-created']
