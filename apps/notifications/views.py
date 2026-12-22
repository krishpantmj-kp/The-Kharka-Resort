import json
from django.views import View
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import PushSubscription


@method_decorator(csrf_exempt, name="dispatch")
class SubscribeView(View):
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body.decode("utf-8"))
            endpoint = data.get("endpoint")
            keys = data.get("keys", {})
            p256dh = keys.get("p256dh")
            auth = keys.get("auth")

            if not endpoint or not p256dh or not auth:
                return JsonResponse({"status": "error", "message": "Missing subscription keys"}, status=400)

            user_agent = request.META.get("HTTP_USER_AGENT", "")[:255]
            x_forwarded = request.META.get("HTTP_X_FORWARDED_FOR")
            ip = x_forwarded.split(",")[0] if x_forwarded else request.META.get("REMOTE_ADDR")

            subscription, created = PushSubscription.objects.update_or_create(
                endpoint=endpoint,
                defaults={
                    "p256dh": p256dh,
                    "auth": auth,
                    "user_agent": user_agent,
                    "ip_address": ip,
                    "is_active": True,
                }
            )

            return JsonResponse({
                "status": "success",
                "message": "Push notifications subscribed successfully",
                "subscription_id": subscription.id
            })
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=500)


@method_decorator(csrf_exempt, name="dispatch")
class UnsubscribeView(View):
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body.decode("utf-8"))
            endpoint = data.get("endpoint")
            if endpoint:
                PushSubscription.objects.filter(endpoint=endpoint).update(is_active=False)
            return JsonResponse({"status": "success", "message": "Unsubscribed successfully"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=500)


class SubscriptionStatusView(View):
    def get(self, request, *args, **kwargs):
        count = PushSubscription.objects.filter(is_active=True).count()
        return JsonResponse({"active_subscribers": count})
