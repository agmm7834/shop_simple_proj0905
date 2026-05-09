from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Customer, Category, Product, Order, OrderItem
from .serializers import (
    CustomerSerializer,
    CategorySerializer, ProductListSerializer, ProductDetailSerializer,
    OrderCreateSerializer, OrderListSerializer, OrderDetailSerializer
)


# ===== Customer =====

@api_view(['GET', 'POST'])
def customer_list(request):
    if request.method == 'GET':
        customers = Customer.objects.all()
        serializer = CustomerSerializer(customers, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = CustomerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ===== Category =====

@api_view(['GET'])
def category_list(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)


# ===== Product =====

@api_view(['GET'])
def product_list(request):
    products = Product.objects.select_related('category').all()
    serializer = ProductListSerializer(products, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def product_detail(request, pk):
    try:
        product = Product.objects.select_related('category').get(pk=pk)
    except Product.DoesNotExist:
        return Response({'error': 'Product topilmadi'}, status=status.HTTP_404_NOT_FOUND)

    serializer = ProductDetailSerializer(product)
    return Response(serializer.data)


# ===== Order =====

@api_view(['GET'])
def order_list(request):
    orders = Order.objects.select_related('customer').order_by('-created_at')
    serializer = OrderListSerializer(orders, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def order_create(request):
    serializer = OrderCreateSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def order_detail(request, pk):
    try:
        order = Order.objects.get(pk=pk)
    except Order.DoesNotExist:
        return Response({'error': 'Order topilmadi'}, status=status.HTTP_404_NOT_FOUND)

    serializer = OrderDetailSerializer(order)
    return Response(serializer.data)


@api_view(['PATCH'])
def order_cancel(request, pk):
    try:
        order = Order.objects.get(pk=pk)
    except Order.DoesNotExist:
        return Response({'error': 'Order topilmadi'}, status=status.HTTP_404_NOT_FOUND)

    if order.status == 'cancelled':
        return Response({'error': 'Buyurtma allaqachon bekor qilingan'}, status=status.HTTP_400_BAD_REQUEST)

    if order.status == 'delivered':
        return Response({'error': 'Yetkazilgan buyurtmani bekor qilib bo\'lmaydi'}, status=status.HTTP_400_BAD_REQUEST)

    order.status = 'cancelled'
    order.save(update_fields=['status'])
    return Response({'detail': 'Buyurtma bekor qilindi'}, status=status.HTTP_200_OK)