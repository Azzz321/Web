from django.core.management.base import BaseCommand
from api.models import Category, Product


class Command(BaseCommand):
    help = 'Populate database with sample data'

    def handle(self, *args, **kwargs):
        # Create categories
        electronics = Category.objects.create(name='Electronics')
        clothing = Category.objects.create(name='Clothing')
        food = Category.objects.create(name='Food')

        # Create products
        Product.objects.create(
            name='iPhone 15',
            price=999.99,
            description='Latest Apple smartphone with advanced camera',
            count=50,
            is_active=True,
            category=electronics
        )
        Product.objects.create(
            name='MacBook Pro',
            price=2499.99,
            description='Professional laptop for developers',
            count=20,
            is_active=True,
            category=electronics
        )
        Product.objects.create(
            name='T-Shirt',
            price=29.99,
            description='Cotton t-shirt in various colors',
            count=100,
            is_active=True,
            category=clothing
        )
        Product.objects.create(
            name='Jeans',
            price=79.99,
            description='Classic blue jeans',
            count=60,
            is_active=True,
            category=clothing
        )
        Product.objects.create(
            name='Pizza',
            price=12.99,
            description='Delicious pepperoni pizza',
            count=30,
            is_active=True,
            category=food
        )

        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))
