from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField()  # username вместо id

    class Meta:
        model = Product
        fields = ['id', 'name', 'slug', 'description', 'price', 'stock', 'category', 'age_rating', 'created', 'updated', 'author']
        read_only_fields = ['id', 'created', 'updated', 'author']
