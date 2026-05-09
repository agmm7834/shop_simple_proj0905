from django.urls import path
from .views import (
    customer_list,
    category_list,
    product_list,
    product_detail,
    order_list,
    order_create,
    order_detail,
    order_cancel
)

urlpatterns = [
    path('customers/', customer_list, name='customer-list'),
    path('categories/', category_list, name='category-list'),
    path('products/', product_list, name='product-list'),
    path('products/<int:pk>/', product_detail, name='product-detail'),
    path('orders/', order_list, name='order-list'),
    path('orders/create/', order_create, name='order-create'),
    path('orders/<int:pk>/', order_detail, name='order-detail'),
    path('orders/<int:pk>/cancel/', order_cancel, name='order-cancel'),
]