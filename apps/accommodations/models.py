from django.db import models
from django.utils.text import slugify


class RoomCategory(models.Model):
    """
    Room types and accommodation options at The Kharka Resort.
    """
    name = models.CharField(max_length=150, help_text="e.g. 'Deluxe Nature Suite', 'Garden View Cottage'")
    slug = models.SlugField(unique=True, blank=True)
    tagline = models.CharField(max_length=255, default="Comfort and serenity amidst green surroundings")
    description = models.TextField(help_text="Detailed room description and atmosphere.")
    
    # Capacity & Bedding
    max_guests = models.PositiveIntegerField(default=2)
    bed_type = models.CharField(max_length=100, default="1 King Bed or 2 Twin Beds")
    room_size_sqft = models.PositiveIntegerField(default=350, help_text="Size in sq. ft.")
    view_type = models.CharField(max_length=100, default="Garden & Nature View")
    
    # Price
    price_per_night = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Starting price per night in NPR (Leave blank if inquiry only / seasonal)"
    )
    price_label = models.CharField(max_length=100, default="NPR / night + taxes", help_text="Price suffix or policy notice")
    
    # Amenities summary (Newline separated)
    amenities = models.TextField(
        default="High-speed Wi-Fi\nAir Conditioning & Heating\nEn-suite Modern Bathroom\nHot & Cold Shower\nTea/Coffee Maker\nComplimentary Mineral Water\nPrivate Balcony / Veranda\n24-hr Room Service",
        help_text="Enter amenities one per line"
    )
    
    primary_image = models.ImageField(upload_to="rooms/", blank=True, null=True)
    is_available = models.BooleanField(default=True, help_text="Currently open for guest reservations")
    is_featured = models.BooleanField(default=True, help_text="Display on homepage accommodations preview")
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Room Category"
        verbose_name_plural = "Room Categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    def get_amenities_list(self):
        return [a.strip() for a in self.amenities.split("\n") if a.strip()]


class RoomImage(models.Model):
    """
    Additional gallery photos for a specific room category.
    """
    room = models.ForeignKey(RoomCategory, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="rooms/gallery/")
    caption = models.CharField(max_length=200, blank=True)
    alt_text = models.CharField(max_length=200, default="Room interior photo")
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]
        verbose_name = "Room Image"
        verbose_name_plural = "Room Images"

    def __str__(self):
        return f"{self.room.name} Image #{self.id}"
