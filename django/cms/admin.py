from django.contrib import admin
from .models import Banner, Testimonial

@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "display_order")
    list_filter = ("is_active",)
    search_fields = ("title",)

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "is_active", "display_order")
    list_filter = ("is_active",)
    search_fields = ("name", "location")
