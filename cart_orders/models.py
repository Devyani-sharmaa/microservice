from django.db import models
from django.contrib.auth.models import User
from products.models import Product
import uuid


class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.product.name}"


class Order(models.Model):
    ORDER_STATUS = (
        ('PLACED', 'PLACED'),
        ('PACKED', 'PACKED'),
        ('OUT_FOR_DELIVERY', 'OUT_FOR_DELIVERY'),
        ('DELIVERED', 'DELIVERED'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    reference_id = models.UUIDField(default=uuid.uuid4, editable=False)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=50, choices=ORDER_STATUS, default='PLACED')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.reference_id)