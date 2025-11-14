from django.contrib import admin
from .models import DeliveryZone, Pincode

@admin.register(DeliveryZone)
class DeliveryZoneAdmin(admin.ModelAdmin):
    list_display = ("name", "base_shipping", "free_shipping_above", "is_active")
    list_filter = ("is_active",)

@admin.register(Pincode)
class PincodeAdmin(admin.ModelAdmin):
    list_display = ("pincode", "zone", "delivery_available")
    list_filter = ("delivery_available", "zone")
    search_fields = ("pincode",)
