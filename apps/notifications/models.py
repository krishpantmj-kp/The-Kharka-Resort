from django.db import models


class PushSubscription(models.Model):
    """
    Subscribed client devices for Web Push Notifications via VAPID.
    """
    endpoint = models.TextField(unique=True)
    p256dh = models.CharField(max_length=255)
    auth = models.CharField(max_length=255)
    user_agent = models.CharField(max_length=255, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Push Subscription"
        verbose_name_plural = "Push Subscriptions"

    def __str__(self):
        return f"Subscription #{self.id} ({self.created_at.strftime('%Y-%m-%d')})"


class PushNotification(models.Model):
    """
    Broadcast announcements and resort updates composed in CMS.
    """
    STATUS_DRAFT = "draft"
    STATUS_QUEUED = "queued"
    STATUS_SENT = "sent"
    STATUS_FAILED = "failed"

    STATUS_CHOICES = [
        (STATUS_DRAFT, "Draft"),
        (STATUS_QUEUED, "Queued for Broadcast"),
        (STATUS_SENT, "Broadcast Sent"),
        (STATUS_FAILED, "Failed / Partial Delivery"),
    ]

    title = models.CharField(max_length=150, default="Special Update from The Kharka Resort")
    body = models.TextField(help_text="Notification message text")
    url = models.CharField(max_length=255, default="/", help_text="Destination URL when clicked (e.g. /offers/ or /facilities/)")
    icon = models.CharField(max_length=255, default="/static/icons/icon-192x192.png")
    image = models.ImageField(upload_to="notifications/", blank=True, null=True, help_text="Optional large banner image for supported devices")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_DRAFT)
    sent_count = models.PositiveIntegerField(default=0)
    failure_count = models.PositiveIntegerField(default=0)
    sent_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Web Push Notification"
        verbose_name_plural = "Web Push Notifications"

    def __str__(self):
        return f"{self.title} [{self.get_status_display()}]"
