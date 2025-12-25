from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    # HTML
    path('', views.product_list_view, name='product_list'),
    path('add/', views.product_create_view, name='product_create'),
    path('<slug:slug>/', views.product_detail_view, name='product_detail'),
    path('list18', views.product_list18_view, name='product_list18'),
    # API
    path('api/products/', views.ProductListAPI.as_view(), name='api_product_list'),
    path('api/products/<slug:slug>/', views.ProductDetailAPI.as_view(), name='api_product_detail'),
]
