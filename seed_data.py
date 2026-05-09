import os
import django
import random
from decimal import Decimal

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from shop_app.models import Customer, Category, Product, Order, OrderItem


def create_customers():
    customers = []
    data = [
        ("Ali Valiyev", "+998901234567"),
        ("Sardor Karimov", "+998912345678"),
        ("Nodira Rahimova", "+998933456789"),
        ("Jasur Toshmatov", "+998944567890"),
        ("Dilnoza Azimova", "+998955678901"),
        ("Bobur Hasanov", "+998966789012"),
        ("Malika Umarova", "+998977890123"),
    ]
    for name, phone in data:
        customer = Customer.objects.create(name=name, phone=phone)
        customers.append(customer)
    return customers


def create_categories():
    names = ["Electronics", "Clothes", "Books", "Food"]
    categories = []
    for name in names:
        cat = Category.objects.create(name=name)
        categories.append(cat)
    return categories


def create_products(categories):
    products = []
    product_names = [
        "Phone", "Laptop", "T-Shirt", "Jeans", "Novel",
        "Python Book", "Pizza", "Burger", "Headphones", "Watch"
    ]
    for name in product_names:
        product = Product.objects.create(
            category=random.choice(categories),
            name=name,
            price=Decimal(random.randint(10, 1000)),
            stock=random.randint(1, 50),
        )
        products.append(product)
    return products


def create_orders(customers, products):
    orders = []
    for i in range(13):
        customer = random.choice(customers)
        order = Order.objects.create(
            customer=customer,
            address=f"Tashkent, Street {i+1}",
            status=random.choice(["pending", "shipped", "delivered", "cancelled"])
        )
        for _ in range(random.randint(1, 3)):
            product = random.choice(products)
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=random.randint(1, 5),
                price=product.price
            )
        orders.append(order)
    return orders


def run():
    print("Seeding started...")
    customers = create_customers()
    categories = create_categories()
    products = create_products(categories)
    orders = create_orders(customers, products)
    print(f"Created: {len(customers)} customers")
    print(f"Created: {len(categories)} categories")
    print(f"Created: {len(products)} products")
    print(f"Created: {len(orders)} orders")
    print("Seeding finished!")


if __name__ == "__main__":
    run()