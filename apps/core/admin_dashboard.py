from apps.bookings.models import Inquiry
from apps.notifications.models import PushSubscription, PushNotification
from apps.facilities.models import Facility
from apps.dining.models import MenuCategory, MenuItem
from apps.core.models import ResortProfile, SpecialOffer, GalleryItem, Testimonial, FAQ
from apps.assistant.models import KnowledgeItem


def pending_inquiries_badge(request):
    """
    Returns live count of new/pending customer inquiries for the Unfold sidebar badge.
    """
    try:
        count = Inquiry.objects.filter(status=Inquiry.STATUS_NEW).count()
        return str(count) if count > 0 else ""
    except Exception:
        return ""


def dashboard_callback(request, context):
    """
    Unfold Executive Dashboard summary statistics, quick actions, and live feeds.
    """
    try:
        resort = ResortProfile.get_solo()
    except Exception:
        resort = None

    total_inquiries = Inquiry.objects.count()
    new_inquiries = Inquiry.objects.filter(status=Inquiry.STATUS_NEW).count()
    confirmed_inquiries = Inquiry.objects.filter(status=Inquiry.STATUS_CONFIRMED).count()
    recent_inquiries = Inquiry.objects.all().order_by("-created_at")[:6]

    total_menu_items = MenuItem.objects.filter(is_available=True).count()
    menu_categories_count = MenuCategory.objects.filter(is_active=True).count()
    chef_specials_count = MenuItem.objects.filter(is_chef_special=True, is_available=True).count()
    veg_items_count = MenuItem.objects.filter(is_vegetarian=True, is_available=True).count()

    available_facilities = Facility.objects.filter(status=Facility.STATUS_AVAILABLE).count()
    upcoming_facilities = Facility.objects.filter(
        status__in=[Facility.STATUS_UNDER_CONSTRUCTION, Facility.STATUS_PLANNED]
    ).count()
    all_facilities = Facility.objects.all().order_by("display_order")[:6]

    total_subscribers = PushSubscription.objects.filter(is_active=True).count()
    sent_notifications = PushNotification.objects.filter(status=PushNotification.STATUS_SENT).count()

    gallery_count = GalleryItem.objects.count()
    active_offers_count = SpecialOffer.objects.filter(is_active=True).count()
    testimonials_count = Testimonial.objects.filter(is_published=True).count()
    faq_count = FAQ.objects.filter(is_published=True).count()
    knowledge_count = KnowledgeItem.objects.filter(is_active=True).count()

    context.update({
        "resort_profile": resort,
        "total_inquiries": total_inquiries,
        "new_inquiries": new_inquiries,
        "confirmed_inquiries": confirmed_inquiries,
        "recent_inquiries": recent_inquiries,
        "total_menu_items": total_menu_items,
        "menu_categories_count": menu_categories_count,
        "chef_specials_count": chef_specials_count,
        "veg_items_count": veg_items_count,
        "available_facilities": available_facilities,
        "upcoming_facilities": upcoming_facilities,
        "all_facilities": all_facilities,
        "total_subscribers": total_subscribers,
        "sent_notifications": sent_notifications,
        "gallery_count": gallery_count,
        "active_offers_count": active_offers_count,
        "testimonials_count": testimonials_count,
        "faq_count": faq_count,
        "knowledge_count": knowledge_count,
    })
    return context
