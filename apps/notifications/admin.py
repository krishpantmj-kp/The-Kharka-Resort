import json
import base64
from django.contrib import admin, messages
from django.utils import timezone
from unfold.admin import ModelAdmin
from unfold.decorators import action
from pywebpush import webpush, WebPushException
from cryptography.hazmat.primitives import serialization
from django.conf import settings
from .models import PushSubscription, PushNotification


@admin.register(PushSubscription)
class PushSubscriptionAdmin(ModelAdmin):
    list_display = ("id", "user_agent_short", "ip_address", "is_active", "created_at")
    list_filter = ("is_active", "created_at")
    search_fields = ("endpoint", "ip_address", "user_agent")
    readonly_fields = ("endpoint", "p256dh", "auth", "created_at", "updated_at")

    def user_agent_short(self, obj):
        return (obj.user_agent[:45] + "...") if obj.user_agent and len(obj.user_agent) > 45 else obj.user_agent
    user_agent_short.short_description = "Device / Browser"


@admin.register(PushNotification)
class PushNotificationAdmin(ModelAdmin):
    list_display = ("title", "status", "sent_count", "failure_count", "sent_at", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("title", "body", "url")
    readonly_fields = ("sent_count", "failure_count", "sent_at", "created_at")
    actions = ["send_broadcast_now"]

    def _broadcast_notification(self, request, notification):
        vapid_private_key = getattr(settings, "VAPID_PRIVATE_KEY", "")
        vapid_email = getattr(settings, "VAPID_ADMIN_EMAIL", "info@kharkaresort.com")

        if not vapid_private_key:
            self.message_user(request, "VAPID Private Key is missing in environment variables.", level=messages.ERROR)
            return

        # Convert PEM private key to base64url DER format expected by pywebpush/py_vapid
        if "BEGIN" in vapid_private_key:
            try:
                pem_key = serialization.load_pem_private_key(vapid_private_key.encode("utf-8"), password=None)
                raw_der = pem_key.private_bytes(
                    encoding=serialization.Encoding.DER,
                    format=serialization.PrivateFormat.PKCS8,
                    encryption_algorithm=serialization.NoEncryption(),
                )
                vapid_private_key = base64.urlsafe_b64encode(raw_der).decode("utf-8").rstrip("=")
            except Exception as ex:
                self.message_user(request, f"Invalid VAPID Private Key format: {ex}", level=messages.ERROR)
                return

        active_subs = PushSubscription.objects.filter(is_active=True)
        if not active_subs.exists():
            self.message_user(request, "Saved, but no active push subscribers found yet.", level=messages.WARNING)
            return

        payload = json.dumps({
            "title": notification.title,
            "body": notification.body,
            "url": notification.url,
            "icon": notification.icon,
            "image": notification.image.url if notification.image else "",
            "timestamp": int(timezone.now().timestamp() * 1000)
        })

        success = 0
        failed = 0

        for sub in active_subs:
            subscription_info = {
                "endpoint": sub.endpoint,
                "keys": {
                    "p256dh": sub.p256dh,
                    "auth": sub.auth
                }
            }
            try:
                webpush(
                    subscription_info=subscription_info,
                    data=payload,
                    vapid_private_key=vapid_private_key,
                    vapid_claims={"sub": f"mailto:{vapid_email}"},
                    ttl=86400,
                    headers={"Urgency": "high"}
                )
                success += 1
            except WebPushException as ex:
                failed += 1
                if ex.response is not None and ex.response.status_code in (404, 410):
                    sub.is_active = False
                    sub.save()
            except Exception:
                failed += 1

        notification.sent_count = success
        notification.failure_count = failed
        notification.status = PushNotification.STATUS_SENT if success > 0 else PushNotification.STATUS_FAILED
        notification.sent_at = timezone.now()
        notification.save()

        self.message_user(
            request,
            f"🚀 Instant Broadcast '{notification.title}' sent to {success} device(s) ({failed} failed).",
            level=messages.SUCCESS if success > 0 else messages.WARNING
        )

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        # Automatically broadcast immediately when a new notification is created or queued
        if not change or obj.status == PushNotification.STATUS_QUEUED:
            self._broadcast_notification(request, obj)

    @action(description="🚀 Send / Broadcast Notification to All Active Devices")
    def send_broadcast_now(self, request, queryset):
        for notification in queryset:
            self._broadcast_notification(request, notification)
