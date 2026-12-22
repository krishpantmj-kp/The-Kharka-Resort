from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Facility


@admin.register(Facility)
class FacilityAdmin(ModelAdmin):
    list_display = ("name", "category", "status", "estimated_opening", "is_featured_home", "display_order")
    list_filter = ("status", "category", "is_featured_home")
    search_fields = ("name", "description", "tagline", "construction_progress_note")
    prepopulated_fields = {"slug": ("name",)}
    list_editable = ("status", "is_featured_home", "display_order")
    fieldsets = (
        ("Facility Overview", {
            "fields": ("name", "slug", "category", "tagline", "description", "icon", "primary_image")
        }),
        ("Facility Status & Construction Information (Critical)", {
            "fields": (
                "status",
                "construction_progress_note",
                "estimated_opening",
            ),
            "description": "Never mark upcoming or planned facilities as Available. Keep status honest.",
        }),
        ("Features & Display", {
            "fields": ("features", ("is_featured_home", "display_order"))
        }),
    )
