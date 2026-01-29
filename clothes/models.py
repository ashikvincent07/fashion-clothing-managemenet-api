from django.db import models

class Cloth(models.Model):

    name = models.CharField(max_length=200)

    brand = models.CharField(max_length=100, blank=True)

    CATEGORY_CHOICES = [
    ('MEN', 'Men\'s Wear'),
    ('WOMEN', 'Women\'s Wear'),
    ('KIDS', 'Kids\' Wear'),
    ('ACC', 'Accessories'),
    ('UNISEX', 'Unisex'),
    ]

    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default='UNISEX')

    description = models.TextField()

    price = models.DecimalField(max_digits=10, decimal_places=2)

    SIZE_CHOICES = [
        ('S', 'Small'),
        ('M', 'Medium'),
        ('L', 'Large'),
        ('XL', 'Extra Large'),
        ('XXL', 'Double Extra Large'),
    ]

    size = models.CharField(max_length=3, choices=SIZE_CHOICES)

    color = models.CharField(max_length=50)

    material = models.CharField(max_length=100)

    stock = models.PositiveIntegerField(default=0)

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return Cloth.name


