from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from apps.accommodations.models import RoomCategory
from apps.facilities.models import Facility


class StaticViewSitemap(Sitemap):
    priority = 0.9
    changefreq = "weekly"

    def items(self):
        return [
            "core:home",
            "core:about",
            "accommodations:list",
            "dining:menu",
            "facilities:list",
            "facilities:upcoming",
            "core:events",
            "core:offers",
            "core:gallery",
            "bookings:inquire",
            "core:contact",
            "core:faq",
            "core:privacy",
            "core:terms",
        ]

    def location(self, item):
        return reverse(item)


class RoomSitemap(Sitemap):
    priority = 0.8
    changefreq = "weekly"

    def items(self):
        return RoomCategory.objects.filter(is_available=True)

    def location(self, item):
        return reverse("accommodations:detail", kwargs={"slug": item.slug})


class FacilitySitemap(Sitemap):
    priority = 0.7
    changefreq = "monthly"

    def items(self):
        return Facility.objects.all()

    def location(self, item):
        return reverse("facilities:detail", kwargs={"slug": item.slug})
