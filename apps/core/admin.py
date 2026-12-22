from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline
from .models import ResortProfile, HeroVideo, SpecialOffer, GalleryItem, Testimonial, FAQ


class HeroVideoInline(TabularInline):
    model = HeroVideo
    extra = 1
    fields = ("title", "video_url", "platform", "caption", "display_order", "is_active")


@admin.register(ResortProfile)
class ResortProfileAdmin(ModelAdmin):
    list_display = ("name", "phone_primary", "email_primary", "updated_at")
    inlines = [HeroVideoInline]
    fieldsets = (
        ("Resort Identity & Philosophy", {
            "fields": ("name", "tagline", "short_description", "story", "logo")
        }),
        ("Verified Location & Contacts", {
            "fields": (
                "address_line1",
                "address_line2",
                ("phone_primary", "phone_secondary"),
                ("email_primary", "email_reservations"),
                "whatsapp_number",
                ("latitude", "longitude"),
                "google_maps_embed_url",
            )
        }),
        ("Operating Hours", {
            "fields": (("reception_hours", "restaurant_hours"),)
        }),
        ("Hero Banner & Home Visuals", {
            "fields": (
                "hero_title",
                "hero_subtitle",
                "hero_image",
                ("hero_video_enabled", "hero_video_autoplay"),
            )
        }),
        ("Social Profiles", {
            "fields": (("facebook_url", "instagram_url", "tiktok_url"),)
        }),
    )

    def has_add_permission(self, request):
        # Singleton: allow only 1 profile instance
        return not ResortProfile.objects.exists()


@admin.register(HeroVideo)
class HeroVideoAdmin(ModelAdmin):
    list_display = ("title", "caption", "video_url_link", "display_order", "is_active", "created_at")
    list_filter = ("platform", "is_active")
    search_fields = ("title", "caption", "video_url")
    list_editable = ("caption", "display_order", "is_active")
    fieldsets = (
        ("TikTok Video Details", {
            "fields": (
                "title",
                "video_url",
                "caption",
                "platform",
                "poster_image",
                ("display_order", "is_active"),
            ),
            "description": "Paste the exact TikTok video URL (e.g. https://www.tiktok.com/@kharkaresort/video/...). Active videos automatically appear in the Kharka Resort TikTok Videos section.",
        }),
    )

    def video_url_link(self, obj):
        from django.utils.html import format_html
        if obj.video_url:
            return format_html(
                '<a href="{}" target="_blank" rel="noopener noreferrer" style="color:#15803D; font-weight:700; text-decoration:none;">🔗 Open TikTok Video ↗</a>',
                obj.video_url,
            )
        return "—"
    video_url_link.short_description = "TikTok Link"


@admin.register(SpecialOffer)
class SpecialOfferAdmin(ModelAdmin):
    list_display = ("title", "badge", "discount_text", "valid_from", "valid_until", "is_active")
    list_filter = ("is_active", "valid_until")
    search_fields = ("title", "description", "discount_text")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(GalleryItem)
class GalleryItemAdmin(ModelAdmin):
    list_display = ("thumbnail_preview", "title", "category", "display_order", "is_featured", "created_at")
    list_display_links = ("thumbnail_preview", "title")
    list_filter = ("category", "is_featured")
    search_fields = ("title", "caption", "alt_text")
    list_editable = ("display_order", "is_featured")

    def thumbnail_preview(self, obj):
        if obj.image:
            from django.utils.html import format_html
            return format_html(
                '<img src="{}" style="width:56px; height:40px; object-fit:cover; border-radius:6px; border:1px solid #D8CAB5;" />',
                obj.image.url,
            )
        return "—"
    thumbnail_preview.short_description = "Photo"


@admin.register(Testimonial)
class TestimonialAdmin(ModelAdmin):
    list_display = ("guest_name", "guest_location", "rating", "stay_date", "is_verified", "is_published")
    list_filter = ("is_verified", "is_published", "rating")
    search_fields = ("guest_name", "comment", "guest_location")
    list_editable = ("is_published",)


@admin.register(FAQ)
class FAQAdmin(ModelAdmin):
    list_display = ("question", "category", "display_order", "is_published", "updated_at")
    list_filter = ("category", "is_published")
    search_fields = ("question", "answer")
    list_editable = ("display_order", "is_published")
