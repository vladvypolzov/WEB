from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .forms import ProductForm

from rest_framework import generics, permissions
from .serializers import ProductSerializer

def product_create_view(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.author = request.user
            product.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'products/product_add.html', {'form': form})

def product_list_view(request):
    products = Product.objects.all()
    # можно фильтровать по age
    if hasattr(request.user, 'profile') and request.user.profile.age < 18:
        products = products.exclude(age_rating='18+')
    return render(request, 'products/product_list.html', {'products': products})

def product_list18_view(request):
    if hasattr(request.user, 'profile') and request.user.profile.age >= 18:
        products = Product.objects.filter(age_rating='18+')
    else:
        products = Product.objects.none()  # или редирект на страницу "нет доступа"
    return render(request, 'products/product_list18.html', {'products': products})


def product_detail_view(request, slug):
    product = get_object_or_404(Product, slug=slug)
    if product.age_rating == '18+' and request.user.profile.age < 18:
        return redirect('no_access')  # или страница запрета
    return render(request, 'products/product_detail.html', {'product': product})



class ProductListAPI(generics.ListAPIView):
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        qs = Product.objects.all()
        user = self.request.user
        if user.is_authenticated and hasattr(user, 'profile'):
            if user.profile.age < 18:
                qs = qs.exclude(age_rating='18+')
        else:
            qs = qs.exclude(age_rating='18+')
        return qs

class ProductDetailAPI(generics.RetrieveAPIView):
    serializer_class = ProductSerializer
    lookup_field = 'slug'
    permission_classes = [permissions.AllowAny]
    queryset = Product.objects.all()
