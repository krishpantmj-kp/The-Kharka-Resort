from django.conf import settings
from apps.core.models import ResortProfile


def resort_global_context(request):
    """
    Supplies the verified ResortProfile and VAPID public key to every template.
    """
    try:
        resort = ResortProfile.get_solo()
    except Exception:
        resort = None

    return {
        "resort": resort,
        "VAPID_PUBLIC_KEY": getattr(settings, "VAPID_PUBLIC_KEY", ""),
        "SITE_URL": getattr(settings, "SITE_URL", "http://localhost:8000"),
    }
