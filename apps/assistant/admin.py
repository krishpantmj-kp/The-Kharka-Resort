from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import KnowledgeItem


@admin.register(KnowledgeItem)
class KnowledgeItemAdmin(ModelAdmin):
    list_display = ("title", "category", "action_button_label", "is_active", "display_order", "updated_at")
    list_filter = ("category", "is_active")
    search_fields = ("title", "keywords", "answer_text")
    list_editable = ("is_active", "display_order")
    fieldsets = (
        ("Knowledge Entry", {
            "fields": ("title", "category", "keywords", "answer_text")
        }),
        ("Suggested Action / Link", {
            "fields": ("action_button_label", "action_button_url")
        }),
        ("Settings", {
            "fields": (("is_active", "display_order"),)
        }),
    )
