from django.db import models
from django.utils.text import slugify


class ResortProfile(models.Model):
    """
    Core resort business info, location, contact, and branding.
    Single instance CMS-managed source of truth.
    """
    name = models.CharField(max_length=200, default="The Kharka Resort")
    tagline = models.CharField(max_length=300, default="Serene Nature Hospitality in Far-Western Nepal")
    short_description = models.TextField(
        default="An enchanting oasis in Mahendranagar, Kanchanpur, offering warm Terai hospitality, lush gardens, authentic dining, and peaceful retreat spaces."
    )
    story = models.TextField(
        help_text="Detailed story of the resort, background, and philosophy.",
        blank=True
    )
    
    # Verified Contact details
    address_line1 = models.CharField(max_length=255, default="Bhimdatta Municipality (Mahendranagar)")
    address_line2 = models.CharField(max_length=255, default="Kanchanpur District, Sudurpashchim Province, Nepal")
    phone_primary = models.CharField(max_length=50, default="+977-98587508701", help_text="Verified resort phone number")
    phone_secondary = models.CharField(max_length=50, blank=True, help_text="Alternative contact number")
    email_primary = models.EmailField(default="info@kharkaresort.com")
    email_reservations = models.EmailField(blank=True, default="bookings@kharkaresort.com")
    whatsapp_number = models.CharField(max_length=50, blank=True, default="+97798587508701", help_text="For WhatsApp direct chat inquiries")
    
    # Operating Hours
    reception_hours = models.CharField(max_length=100, default="6:00 AM – 10:00 PM Daily")
    restaurant_hours = models.CharField(max_length=100, default="7:00 AM – 10:30 PM Daily")
    
    # Geo / Map
    latitude = models.DecimalField(max_digits=9, decimal_places=6, default=28.964100, help_text="Resort latitude coordinates")
    longitude = models.DecimalField(max_digits=9, decimal_places=6, default=80.179700, help_text="Resort longitude coordinates")
    google_maps_embed_url = models.URLField(
        blank=True,
        default="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d112345.5!2d80.1!3d28.96!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x39a1b0c000000001%3A0x0!2sMahendranagar%2C+Nepal!5e0!3m2!1sen!2snp!4v1",
        help_text="Embed link for interactive map"
    )
    
    # Social Media
    facebook_url = models.URLField(blank=True, default="https://www.facebook.com/GRVRestaurant")
    instagram_url = models.URLField(blank=True, default="https://instagram.com")
    tiktok_url = models.URLField(blank=True, default="https://www.tiktok.com/@kharkaresort?is_from_webapp=1&sender_device=pc")
    
    # Meta / Branding
    hero_title = models.CharField(max_length=200, default="Where Serenity Meets Natural Elegance")
    hero_subtitle = models.CharField(max_length=300, default="Experience authentic hospitality, tranquil garden dining, and refined comfort in Mahendranagar.")
    hero_image = models.ImageField(upload_to="hero/", blank=True, null=True, help_text="High-resolution hero banner fallback/poster")
    hero_video_enabled = models.BooleanField(
        default=True,
        help_text="Enable background/interactive video stream in hero section"
    )
    hero_video_autoplay = models.BooleanField(
        default=True,
        help_text="Automatically play muted video in background on page load"
    )
    logo = models.ImageField(upload_to="branding/", blank=True, null=True)
    
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Resort Profile & Contact"
        verbose_name_plural = "Resort Profile & Contact"

    def __str__(self):
        return self.name

    @property
    def active_hero_videos(self):
        return self.hero_videos.none()

    @property
    def active_tiktok_videos(self):
        return self.hero_videos.filter(is_active=True).order_by("display_order", "-created_at")

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(id=1)
        return obj


class HeroVideo(models.Model):
    """
    CMS-managed video stream (TikTok, YouTube, or direct MP4/WebM)
    for the Hero Banner and Media Showcase.
    """
    PLATFORM_TIKTOK = "tiktok"
    PLATFORM_YOUTUBE = "youtube"
    PLATFORM_DIRECT = "direct"

    PLATFORM_CHOICES = [
        (PLATFORM_TIKTOK, "TikTok Video / Reel"),
        (PLATFORM_YOUTUBE, "YouTube Video / Short"),
        (PLATFORM_DIRECT, "Direct Video File (MP4/WebM)"),
    ]

    resort_profile = models.ForeignKey(
        ResortProfile,
        on_delete=models.CASCADE,
        related_name="hero_videos",
        default=1,
    )
    title = models.CharField(max_length=200, help_text="e.g. Resort Walkway Evening Ambiance")
    video_url = models.URLField(
        help_text="Paste full TikTok URL (https://www.tiktok.com/@kharkaresort/video/...) or YouTube URL"
    )
    platform = models.CharField(
        max_length=20,
        choices=PLATFORM_CHOICES,
        default=PLATFORM_TIKTOK,
        help_text="Platform provider"
    )
    caption = models.CharField(
        max_length=255,
        blank=True,
        help_text="Short label or description displayed on video switcher"
    )
    poster_image = models.ImageField(
        upload_to="hero_videos/",
        blank=True,
        null=True,
        help_text="Optional custom preview poster before video streams"
    )
    display_order = models.PositiveIntegerField(default=0, help_text="Lower numbers appear first")
    is_active = models.BooleanField(default=True, help_text="Show this video in the rotation")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "-created_at"]
        verbose_name = "TikTok & Showcase Video"
        verbose_name_plural = "TikTok & Showcase Videos"

    def __str__(self):
        return f"{self.title} ({self.get_platform_display()})"

    @property
    def embed_id(self):
        """Extract the numeric ID or YouTube key from video_url."""
        import re
        url = self.video_url.strip() if self.video_url else ""
        if "tiktok.com" in url:
            # Matches /video/7534717896136772872
            match = re.search(r"/video/(\d+)", url)
            if match:
                return match.group(1)
        elif "youtu.be" in url or "youtube.com" in url:
            # Matches youtu.be/ID or watch?v=ID or /shorts/ID
            match = re.search(r"(?:v=|\/shorts\/|youtu\.be\/)([a-zA-Z0-9_-]{11})", url)
            if match:
                return match.group(1)
        return ""

    @property
    def tiktok_username(self):
        """Extract @username from the TikTok URL or default to @kharkaresort."""
        import re
        url = self.video_url.strip() if self.video_url else ""
        match = re.search(r"tiktok\.com/(@[a-zA-Z0-9_.-]+)", url)
        if match:
            return match.group(1)
        return "@kharkaresort"

    @property
    def clean_tiktok_url(self):
        """Exact TikTok video URL for opening in a new tab and querying oEmbed."""
        url = self.video_url.strip() if self.video_url else ""
        if self.embed_id and "tiktok.com" in url:
            return f"https://www.tiktok.com/{self.tiktok_username}/video/{self.embed_id}"
        return url

    @property
    def embed_url(self):
        """Construct muted player-ready embed URL (no sound autoplay)."""
        video_id = self.embed_id
        if self.platform == self.PLATFORM_TIKTOK and video_id:
            return f"https://www.tiktok.com/player/v1/{video_id}?autoplay=1&mute=1&loop=1&music_info=0&description=0&rel=0"
        elif self.platform == self.PLATFORM_YOUTUBE and video_id:
            return f"https://www.youtube.com/embed/{video_id}?autoplay=1&mute=1&loop=1&playlist={video_id}&playsinline=1&controls=0&modestbranding=1"
        return self.video_url


class SpecialOffer(models.Model):
    """
    CMS-managed special promotions and packages.
    """
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    badge = models.CharField(max_length=50, default="Special Offer", help_text="e.g., 'Seasonal Discount', 'Weekend Getaway'")
    discount_text = models.CharField(max_length=100, help_text="e.g., '15% Off on Weekday Stays'")
    description = models.TextField()
    features = models.TextField(help_text="Newline separated list of inclusions")
    valid_from = models.DateField()
    valid_until = models.DateField()
    image = models.ImageField(upload_to="offers/", blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Special Offer & Package"
        verbose_name_plural = "Special Offers & Packages"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_features_list(self):
        return [f.strip() for f in self.features.split("\n") if f.strip()]


class GalleryItem(models.Model):
    """
    Resort photo and media gallery categorized for browsing.
    """
    CATEGORY_CHOICES = [
        ("resort", "Resort Grounds & Architecture"),
        ("rooms", "Rooms & Accommodation"),
        ("dining", "Dining & Garden Cafe"),
        ("events", "Events & Celebrations"),
        ("nature", "Surroundings & Flora"),
    ]
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default="resort")
    image = models.ImageField(upload_to="gallery/")
    caption = models.CharField(max_length=255, blank=True)
    alt_text = models.CharField(max_length=200, help_text="SEO and accessibility description")
    display_order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False, help_text="Display in homepage gallery preview")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "-created_at"]
        verbose_name = "Gallery Item"
        verbose_name_plural = "Gallery Items"

    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"


class Testimonial(models.Model):
    """
    Verified customer feedback and guest reviews.
    """
    guest_name = models.CharField(max_length=150)
    guest_location = models.CharField(max_length=150, blank=True, default="Nepal")
    guest_type = models.CharField(max_length=100, blank=True, help_text="e.g. 'Family Traveler', 'Corporate Retreat', 'Couples Getaway'")
    rating = models.PositiveIntegerField(default=5, help_text="Rating out of 5 stars")
    comment = models.TextField()
    stay_date = models.CharField(max_length=100, blank=True, default="Recent Stay")
    avatar = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    is_verified = models.BooleanField(default=True)
    is_published = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "-created_at"]
        verbose_name = "Guest Testimonial"
        verbose_name_plural = "Guest Testimonials"

    def __str__(self):
        return f"{self.guest_name} - {self.rating}★"


class FAQ(models.Model):
    """
    Frequently asked questions managed via CMS and fed into Assistant bot.
    """
    CATEGORY_CHOICES = [
        ("general", "General & Policies"),
        ("rooms", "Rooms & Booking"),
        ("dining", "Dining & Food"),
        ("facilities", "Facilities & Pool"),
        ("events", "Events & Celebrations"),
        ("location", "Location & Transport"),
    ]
    question = models.CharField(max_length=300)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default="general")
    answer = models.TextField()
    display_order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "category"]
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"

    def __str__(self):
        return self.question
