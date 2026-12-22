from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline
from .models import RoomCategory, RoomImage


class RoomImageInline(TabularInline):
    model = RoomImage
    extra = 2
    fields = ("image", "caption", "alt_text", "display_order")


@admin.register(RoomCategory)
class RoomCategoryAdmin(ModelAdmin):
    list_display = ("name", "price_per_night", "max_guests", "room_size_sqft", "is_available", "is_featured", "display_order")
    list_filter = ("is_available", "is_featured")
    search_fields = ("name", "description", "amenities")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [RoomImageInline]
    list_editable = ("is_available", "is_featured", "display_order")
    fieldsets = (
        ("Basic Overview", {
            "fields": ("name", "slug", "tagline", "description", "primary_image")
        }),
        ("Capacity & Dimensions", {
            "fields": (("max_guests", "bed_type"), ("room_size_sqft", "view_type"))
        }),
        ("Pricing & Status", {
            "fields": (("price_per_night", "price_label"), ("is_available", "is_featured", "display_order"))
        }),
        ("Room Amenities", {
            "fields": ("amenities",)
        }),
    )
