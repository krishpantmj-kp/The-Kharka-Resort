"""
URL configuration for The Kharka Resort.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap
from apps.core.sitemaps import StaticViewSitemap, RoomSitemap, FacilitySitemap

sitemaps = {
    "static": StaticViewSitemap,
    "rooms": RoomSitemap,
    "facilities": FacilitySitemap,
}

urlpatterns = [
    # Django Unfold Admin
    path("admin/", admin.site.urls),
    
    # Core resort pages, sitemap, robots, manifest, service worker
    path("", include("apps.core.urls")),
    
    # App-specific endpoints
    path("accommodations/", include("apps.accommodations.urls")),
    path("dining/", include("apps.dining.urls")),
    path("facilities/", include("apps.facilities.urls")),
    path("bookings/", include("apps.bookings.urls")),
    path("notifications/", include("apps.notifications.urls")),
    path("assistant/", include("apps.assistant.urls")),
    
    # SEO Sitemap
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="django.contrib.sitemaps.views.sitemap"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
