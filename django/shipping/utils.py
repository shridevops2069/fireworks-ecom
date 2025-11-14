from decimal import Decimal
from .models import Pincode

def calculate_shipping(subtotal, pincode_str):
    try:
        pin = Pincode.objects.select_related("zone").get(pincode=pincode_str, delivery_available=True)
    except Pincode.DoesNotExist:
        return Decimal("0"), False

    zone = pin.zone
    if subtotal >= zone.free_shipping_above > 0:
        return Decimal("0"), True
    return zone.base_shipping, True
