from django.db import models


class KnowledgeItem(models.Model):
    """
    Structured question-and-answer repository for the Kharka Resort Assistant widget.
    Matches queries against published resort knowledge.
    """
    CATEGORY_CHOICES = [
        ("facilities", "Facilities & Upcoming Projects"),
        ("rooms", "Rooms & Stays"),
        ("dining", "Dining & Garden Cafe"),
        ("events", "Events, Parties & Gatherings"),
        ("contact", "Location, Contact & Directions"),
        ("booking", "Booking & Payment Policies"),
        ("general", "General Resort Policies"),
    ]

    title = models.CharField(max_length=200, help_text="Short label or query summary")
    keywords = models.CharField(
        max_length=400,
        help_text="Comma-separated trigger words/phrases (e.g. 'swimming pool, pool, swim, under construction, when pool open')"
    )
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default="general")
    answer_text = models.TextField(help_text="Clear, honest, verified response text.")
    
    # Action link inside the chat
    action_button_label = models.CharField(max_length=100, blank=True, help_text="e.g. 'View Upcoming Facilities', 'Book a Room', 'Contact Us'")
    action_button_url = models.CharField(max_length=255, blank=True, help_text="e.g. '/facilities/#upcoming', '/bookings/inquire/', '/contact/'")
    
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "title"]
        verbose_name = "Assistant Knowledge Item"
        verbose_name_plural = "Assistant Knowledge Items"

    def __str__(self):
        return f"[{self.get_category_display()}] {self.title}"

    def get_keywords_list(self):
        return [k.strip().lower() for k in self.keywords.split(",") if k.strip()]
