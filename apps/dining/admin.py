from django.contrib import admin
from django.utils.html import format_html
from unfold.admin import ModelAdmin
from .models import MenuCategory, MenuItem


@admin.register(MenuCategory)
class MenuCategoryAdmin(ModelAdmin):
    list_display = ("name", "icon", "item_count", "display_order", "is_active")
    list_editable = ("display_order", "is_active")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}

    def item_count(self, obj):
        return format_html(
            '<span style="font-weight:700; color:#14291D;">{} Dishes</span>',
            obj.items.count(),
        )
    item_count.short_description = "Total Dishes"


@admin.register(MenuItem)
class MenuItemAdmin(ModelAdmin):
    list_display = (
        "name",
        "category",
        "dietary_badge",
        "price",
        "is_chef_special",
        "is_available",
        "display_order",
    )
    list_filter = ("category", "is_vegetarian", "is_chef_special", "is_available")
    search_fields = ("name", "description", "category__name")
    list_editable = ("price", "is_chef_special", "is_available", "display_order")
    list_per_page = 30
    fieldsets = (
        ("Dish Details & Pricing", {
            "fields": (("name", "category"), ("price", "display_order"), "description", "image")
        }),
        ("Dietary & Highlight Tags", {
            "fields": (("is_vegetarian", "is_vegan"), ("is_chef_special", "is_spicy"), "is_available")
        }),
    )

    def dietary_badge(self, obj):
        if obj.is_vegetarian:
            return format_html(
                '<span style="display:inline-flex; align-items:center; gap:4px; padding:2px 8px; border-radius:999px; font-size:11px; font-weight:700; background:#DCFCE7; color:#15803D;">● Pure Veg</span>'
            )
        return format_html(
            '<span style="display:inline-flex; align-items:center; gap:4px; padding:2px 8px; border-radius:999px; font-size:11px; font-weight:700; background:#FEE2E2; color:#B91C1C;">● Non-Veg</span>'
        )
    dietary_badge.short_description = "Type"
