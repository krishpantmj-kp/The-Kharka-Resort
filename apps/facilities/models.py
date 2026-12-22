from django.db import models
from django.utils.text import slugify


class Facility(models.Model):
    """
    Resort facilities, event venues, and upcoming projects.
    Includes explicit facility statuses (Available, Under Construction, Planned, etc.).
    """
    STATUS_AVAILABLE = "available"
    STATUS_UNDER_CONSTRUCTION = "under_construction"
    STATUS_PLANNED = "planned"
    STATUS_TEMPORARILY_UNAVAILABLE = "temp_unavailable"
    STATUS_CLOSED = "closed"

    STATUS_CHOICES = [
        (STATUS_AVAILABLE, "Available / Open"),
        (STATUS_UNDER_CONSTRUCTION, "Under Construction (Coming Soon)"),
        (STATUS_PLANNED, "Planned for Future Expansion"),
        (STATUS_TEMPORARILY_UNAVAILABLE, "Temporarily Unavailable / Maintenance"),
        (STATUS_CLOSED, "Closed"),
    ]

    CATEGORY_CHOICES = [
        ("hospitality", "Hospitality & Dining"),
        ("outdoor", "Gardens & Nature Spaces"),
        ("events", "Events, Party & Conference Venues"),
        ("wellness", "Recreation & Wellness"),
        ("convenience", "Services & Convenience"),
    ]

    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default="outdoor")
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default=STATUS_AVAILABLE)
    
    tagline = models.CharField(max_length=255, default="Curated for your comfort and celebration")
    description = models.TextField(help_text="Detailed facility description and features.")
    
    # Critical Facility Status & Upcoming Info
    construction_progress_note = models.TextField(
        blank=True,
        help_text="Verified progress notes if under construction (e.g. 'Structural work in progress. Targeted completion pending owner schedule.')"
    )
    estimated_opening = models.CharField(
        max_length=150,
        blank=True,
        help_text="Estimated opening timeline (Only when confirmed, e.g. 'Late 2026' or 'To be announced')"
    )
    
    # Visuals & Metadata
    icon = models.CharField(max_length=50, default="deck", help_text="Material symbol name, e.g. 'pool', 'celebration', 'park', 'wifi', 'restaurant'")
    primary_image = models.ImageField(upload_to="facilities/", blank=True, null=True)
    features = models.TextField(
        blank=True,
        help_text="Newline separated list of highlights/amenities of this facility"
    )
    
    is_featured_home = models.BooleanField(default=True, help_text="Display in homepage facilities highlights")
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Facility & Service"
        verbose_name_plural = "Facilities & Services"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.get_status_display()})"

    @property
    def is_coming_soon(self):
        return self.status in (self.STATUS_UNDER_CONSTRUCTION, self.STATUS_PLANNED)

    def get_features_list(self):
        return [f.strip() for f in self.features.split("\n") if f.strip()]
