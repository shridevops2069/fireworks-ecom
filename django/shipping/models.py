from django.db import models

class DeliveryZone(models.Model):
    name = models.CharField(max_length=100)
    min_order_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    free_shipping_above = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    base_shipping = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Pincode(models.Model):
    pincode = models.CharField(max_length=6, unique=True)
    zone = models.ForeignKey(DeliveryZone, on_delete=models.PROTECT)
    delivery_available = models.BooleanField(default=True)

    def __str__(self):
        return self.pincode
