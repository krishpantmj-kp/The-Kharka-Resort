from django.contrib import admin
from django.utils.html import format_html
from urllib.parse import quote
from unfold.admin import ModelAdmin
from .models import Inquiry


@admin.register(Inquiry)
class InquiryAdmin(ModelAdmin):
    list_display = (
        "full_name",
        "inquiry_type_badge",
        "phone",
        "whatsapp_quick_reply",
        "status",
        "check_in_date",
        "guest_count",
        "created_at",
    )
    list_filter = ("status", "inquiry_type", "created_at")
    search_fields = ("full_name", "email", "phone", "message", "facility_interest")
    list_editable = ("status",)
    readonly_fields = ("created_at", "updated_at", "ip_address")
    list_per_page = 25
    fieldsets = (
        ("Guest Contact", {
            "fields": (("full_name", "phone"), ("email", "ip_address"))
        }),
        ("Inquiry Details", {
            "fields": (
                "inquiry_type",
                ("check_in_date", "check_out_date"),
                ("guest_count", "room_category_preference"),
                ("event_type", "facility_interest"),
                "message",
            )
        }),
        ("Resort Staff Processing", {
            "fields": ("status", "admin_notes", ("created_at", "updated_at"))
        }),
    )

    def inquiry_type_badge(self, obj):
        return format_html(
            '<span style="display:inline-block; padding:2px 8px; border-radius:999px; font-size:11px; font-weight:700; background:#F4EFE6; color:#14291D; border:1px solid #D8CAB5;">{}</span>',
            obj.get_inquiry_type_display(),
        )
    inquiry_type_badge.short_description = "Category"

    def whatsapp_quick_reply(self, obj):
        if not obj.phone:
            return "-"
        clean_phone = "".join(c for c in obj.phone if c.isdigit())
        msg = quote(f"Namaste {obj.full_name}, thank you for your inquiry at The Kharka Resort!")
        return format_html(
            '<a href="https://wa.me/{}?text={}" target="_blank" rel="noopener noreferrer" '
            'style="display:inline-flex; align-items:center; gap:4px; padding:3px 9px; border-radius:6px; '
            'background:#DCFCE7; color:#15803D; font-weight:700; font-size:11px; text-decoration:none;">'
            '💬 WhatsApp</a>',
            clean_phone,
            msg,
        )
    whatsapp_quick_reply.short_description = "Quick Reply"
