from django.utils import timezone
from django.db import models

class Order(models.Model):
    STATUS_CHOICES = [
        ('ongoing', 'Ongoing'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]

    order_no = models.CharField(max_length=100, unique=True, default="ORDER0000")
    product_name = models.CharField(max_length=255, default="Unknown Product")
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    discount_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ongoing')
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Order #{self.order_no} - {self.product_name}"


class Product(models.Model):
    employe_id = models.IntegerField()
    product_name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField()
