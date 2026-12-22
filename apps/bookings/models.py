from django.db import models


class Inquiry(models.Model):
    """
    Customer booking, dining, celebration, upcoming facility alerts and general inquiries.
    """
    TYPE_ROOM = "room"
    TYPE_DINING = "dining"
    TYPE_EVENT = "event"
    TYPE_UPCOMING_FACILITY = "upcoming_facility"
    TYPE_GENERAL = "general"

    INQUIRY_TYPES = [
        (TYPE_ROOM, "Accommodation & Room Stay"),
        (TYPE_DINING, "Dining & Table Reservation Inquiry"),
        (TYPE_EVENT, "Event, Wedding & Celebration Venue"),
        (TYPE_UPCOMING_FACILITY, "Upcoming Facility Notification Request"),
        (TYPE_GENERAL, "General Question / Other"),
    ]

    STATUS_NEW = "new"
    STATUS_CONTACTED = "contacted"
    STATUS_QUOTED = "quoted"
    STATUS_CONFIRMED = "confirmed"
    STATUS_CANCELLED = "cancelled"

    STATUS_CHOICES = [
        (STATUS_NEW, "New / Pending Review"),
        (STATUS_CONTACTED, "Guest Contacted"),
        (STATUS_QUOTED, "Price / Details Quoted"),
        (STATUS_CONFIRMED, "Booking Confirmed"),
        (STATUS_CANCELLED, "Cancelled / Closed"),
    ]

    inquiry_type = models.CharField(max_length=30, choices=INQUIRY_TYPES, default=TYPE_ROOM)
    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=50)
    
    # Stay & Booking details (optional depending on inquiry type)
    room_category_preference = models.CharField(max_length=150, blank=True, help_text="Preferred room or suite if any")
    check_in_date = models.DateField(null=True, blank=True)
    check_out_date = models.DateField(null=True, blank=True)
    guest_count = models.PositiveIntegerField(default=1, null=True, blank=True)
    event_type = models.CharField(max_length=100, blank=True, help_text="e.g. Birthday, Anniversary, Corporate Workshop")
    
    # Specific facility interest (e.g. Swimming Pool alert)
    facility_interest = models.CharField(max_length=150, blank=True)
    
    message = models.TextField(blank=True, help_text="Special requests, dietary preferences, or event requirements")
    
    # Administration & Status
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default=STATUS_NEW)
    admin_notes = models.TextField(blank=True, help_text="Internal notes by resort staff")
    
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Booking & Customer Inquiry"
        verbose_name_plural = "Bookings & Customer Inquiries"

    def __str__(self):
        return f"[{self.get_inquiry_type_display()}] {self.full_name} ({self.created_at.strftime('%b %d, %Y')})"
