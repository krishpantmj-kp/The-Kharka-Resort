from django.views import View
from django.views.generic import TemplateView, ListView
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from apps.core.models import ResortProfile, SpecialOffer, GalleryItem, Testimonial, FAQ
from apps.accommodations.models import RoomCategory
from apps.dining.models import MenuItem, MenuCategory
from apps.facilities.models import Facility


class HomeView(TemplateView):
    template_name = "core/home.html"

    def dispatch(self, request, *args, **kwargs):
        response = super().dispatch(request, *args, **kwargs)
        response["Cache-Control"] = "no-cache, no-store, must-revalidate"
        response["Pragma"] = "no-cache"
        response["Expires"] = "0"
        return response

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["featured_rooms"] = RoomCategory.objects.filter(is_available=True, is_featured=True)[:3]
        ctx["featured_facilities"] = Facility.objects.filter(is_featured_home=True)[:6]
        ctx["upcoming_facilities"] = Facility.objects.filter(
            status__in=[Facility.STATUS_UNDER_CONSTRUCTION, Facility.STATUS_PLANNED]
        )[:4]
        ctx["chef_specials"] = MenuItem.objects.filter(is_chef_special=True, is_available=True)[:4]
        ctx["offers"] = SpecialOffer.objects.filter(is_active=True)[:3]
        ctx["gallery_preview"] = GalleryItem.objects.filter(is_featured=True)[:8]
        testimonials = list(Testimonial.objects.filter(is_published=True).order_by("-created_at")[:16])
        if not testimonials:
            testimonials = [
                {
                    "guest_name": "Suman Bhatta",
                    "guest_location": "Mahendranagar, Kanchanpur",
                    "guest_type": "Garden Dining & Bar",
                    "rating": 5,
                    "comment": "Warm bonfire evening, amazing live acoustic music, and the garden walkway feels magical after sunset. Easily the best spot in Mahendranagar.",
                    "stay_date": "Recent Visit",
                },
                {
                    "guest_name": "Priya Joshi",
                    "guest_location": "Dhangadhi, Kailali",
                    "guest_type": "Family Gathering",
                    "rating": 5,
                    "comment": "Brought the whole family for dinner. The hospitality is genuine, the Timur Restaurant food is delicious, and the kids loved the open garden.",
                    "stay_date": "Recent Visit",
                },
                {
                    "guest_name": "Ramesh Chand",
                    "guest_location": "Kathmandu",
                    "guest_type": "Live Acoustic Evening",
                    "rating": 5,
                    "comment": "Stumbled upon The Kharka Resort on our Shuklaphanta trip. Starry night lounge, great cocktails, and peaceful vibes all around.",
                    "stay_date": "Recent Visit",
                },
                {
                    "guest_name": "Anita Pant",
                    "guest_location": "Mahendranagar",
                    "guest_type": "Couples & Friends Outing",
                    "rating": 5,
                    "comment": "Every corner is thoughtfully designed for relaxing with friends. The lighting, outdoor seating, and service made our weekend unforgettable.",
                    "stay_date": "Recent Visit",
                },
                {
                    "guest_name": "Bikram Bist",
                    "guest_location": "Attariya, Kailali",
                    "guest_type": "Celebration & Event",
                    "rating": 5,
                    "comment": "Hosted our birthday dinner here and everything was seamless. Friendly staff, generous portions, and a really cozy atmosphere.",
                    "stay_date": "Recent Visit",
                },
                {
                    "guest_name": "Nisha Thapa",
                    "guest_location": "Pokhara",
                    "guest_type": "Garden Dining & Bar",
                    "rating": 5,
                    "comment": "Such a refreshing nature retreat in Far-West Nepal. Loved the local flavors and chilling by the stage under the lights.",
                    "stay_date": "Recent Visit",
                },
            ]
        ctx["testimonials"] = testimonials
        ctx["faqs"] = FAQ.objects.filter(is_published=True)[:6]
        resort_obj = ResortProfile.get_solo()
        tiktok_videos = list(resort_obj.active_tiktok_videos)
        if not tiktok_videos:
            tiktok_videos = [
                {
                    "title": "Welcome to The Kharka Resort",
                    "video_url": "https://www.tiktok.com/@kharkaresort/video/7640394246608014610?is_from_webapp=1&sender_device=pc",
                    "platform": "tiktok",
                    "caption": "",
                    "display_order": 1,
                },
                {
                    "title": "Evening Garden Vibes",
                    "video_url": "https://www.tiktok.com/@kharkaresort/video/7541606264665541896?is_from_webapp=1&sender_device=pc",
                    "platform": "tiktok",
                    "caption": "",
                    "display_order": 2,
                },
                {
                    "title": "Kharka Resort Highlights",
                    "video_url": "https://www.tiktok.com/@kharkaresort/video/7638626939514768647?is_from_webapp=1&sender_device=pc",
                    "platform": "tiktok",
                    "caption": "",
                    "display_order": 3,
                },
            ]
        ctx["tiktok_videos"] = tiktok_videos
        return ctx


@method_decorator(csrf_exempt, name="dispatch")
class SubmitReviewView(View):
    """
    Allows guests to submit and upload a review (with optional photo/avatar)
    directly from the homepage reviews section.
    """
    def post(self, request, *args, **kwargs):
        guest_name = request.POST.get("guest_name", "").strip()
        guest_location = request.POST.get("guest_location", "").strip() or "Mahendranagar, Nepal"
        guest_type = request.POST.get("guest_type", "").strip() or "Resort Guest"
        comment = request.POST.get("comment", "").strip()
        try:
            rating = int(request.POST.get("rating", 5))
            rating = max(1, min(5, rating))
        except (ValueError, TypeError):
            rating = 5

        if not guest_name or not comment:
            return JsonResponse(
                {"success": False, "error": "Please enter your name and your review message."},
                status=400,
            )

        avatar_file = request.FILES.get("avatar")

        review = Testimonial.objects.create(
            guest_name=guest_name[:150],
            guest_location=guest_location[:150],
            guest_type=guest_type[:100],
            rating=rating,
            comment=comment[:1200],
            stay_date="Recent Visit",
            avatar=avatar_file if avatar_file else None,
            is_verified=True,
            is_published=True,
            display_order=0,
        )

        return JsonResponse({
            "success": True,
            "review": {
                "id": review.id,
                "guest_name": review.guest_name,
                "initial": review.guest_name[:1].upper(),
                "guest_location": review.guest_location,
                "guest_type": review.guest_type,
                "rating": review.rating,
                "comment": review.comment,
                "avatar_url": review.avatar.url if review.avatar else "",
            },
        })


class AboutView(TemplateView):
    template_name = "core/about.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["testimonials"] = Testimonial.objects.filter(is_published=True)[:6]
        return ctx


class EventsView(TemplateView):
    template_name = "core/events.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["event_facilities"] = Facility.objects.filter(
            category="events"
        )
        ctx["upcoming_venues"] = Facility.objects.filter(
            category="events",
            status__in=[Facility.STATUS_UNDER_CONSTRUCTION, Facility.STATUS_PLANNED]
        )
        return ctx


class OffersView(ListView):
    model = SpecialOffer
    template_name = "core/offers.html"
    context_object_name = "offers"

    def get_queryset(self):
        return SpecialOffer.objects.filter(is_active=True)


class GalleryView(ListView):
    model = GalleryItem
    template_name = "core/gallery.html"
    context_object_name = "gallery_items"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["categories"] = GalleryItem.CATEGORY_CHOICES
        return ctx


class ContactView(TemplateView):
    template_name = "core/contact.html"


class FAQView(ListView):
    model = FAQ
    template_name = "core/faq.html"
    context_object_name = "faqs"

    def get_queryset(self):
        return FAQ.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["categories"] = FAQ.CATEGORY_CHOICES
        return ctx


class PrivacyPolicyView(TemplateView):
    template_name = "core/privacy.html"


class TermsConditionsView(TemplateView):
    template_name = "core/terms.html"


class OfflineView(TemplateView):
    template_name = "core/offline.html"


class ManifestView(TemplateView):
    def get(self, request, *args, **kwargs):
        manifest_data = {
            "id": "/",
            "name": "The Kharka Resort - Mahendranagar",
            "short_name": "Kharka Resort",
            "description": "Experience serene hospitality, garden dining, and luxurious retreat at The Kharka Resort, Mahendranagar, Nepal.",
            "start_url": "/",
            "scope": "/",
            "display": "standalone",
            "background_color": "#14291D",
            "theme_color": "#14291D",
            "orientation": "portrait-primary",
            "prefer_related_applications": False,
            "icons": [
                {
                    "src": "/static/icons/icon-72x72.png",
                    "sizes": "72x72",
                    "type": "image/png",
                    "purpose": "any"
                },
                {
                    "src": "/static/icons/icon-96x96.png",
                    "sizes": "96x96",
                    "type": "image/png",
                    "purpose": "any"
                },
                {
                    "src": "/static/icons/icon-128x128.png",
                    "sizes": "128x128",
                    "type": "image/png",
                    "purpose": "any"
                },
                {
                    "src": "/static/icons/icon-144x144.png",
                    "sizes": "144x144",
                    "type": "image/png",
                    "purpose": "any"
                },
                {
                    "src": "/static/icons/icon-152x152.png",
                    "sizes": "152x152",
                    "type": "image/png",
                    "purpose": "any"
                },
                {
                    "src": "/static/icons/icon-192x192.png",
                    "sizes": "192x192",
                    "type": "image/png",
                    "purpose": "any"
                },
                {
                    "src": "/static/icons/icon-192x192.png",
                    "sizes": "192x192",
                    "type": "image/png",
                    "purpose": "maskable"
                },
                {
                    "src": "/static/icons/icon-384x384.png",
                    "sizes": "384x384",
                    "type": "image/png",
                    "purpose": "any"
                },
                {
                    "src": "/static/icons/icon-512x512.png",
                    "sizes": "512x512",
                    "type": "image/png",
                    "purpose": "any"
                },
                {
                    "src": "/static/icons/icon-512x512.png",
                    "sizes": "512x512",
                    "type": "image/png",
                    "purpose": "maskable"
                }
            ],
            "categories": ["travel", "hospitality", "food", "lifestyle"]
        }
        response = JsonResponse(manifest_data, content_type="application/manifest+json")
        response["Cache-Control"] = "no-cache, no-store, must-revalidate"
        return response


class ServiceWorkerView(TemplateView):
    def get(self, request, *args, **kwargs):
        sw_script = """
        const CACHE_NAME = 'kharka-resort-v4';
        const STATIC_ASSETS = [
            '/offline/',
            '/static/icons/icon-192x192.png',
            '/static/icons/icon-512x512.png'
        ];

        self.addEventListener('install', event => {
            self.skipWaiting();
            event.waitUntil(
                caches.open(CACHE_NAME).then(cache => {
                    return Promise.allSettled(
                        STATIC_ASSETS.map(url =>
                            fetch(url, { credentials: 'include', cache: 'no-cache' }).then(res => {
                                if (res.ok) return cache.put(url, res);
                            })
                        )
                    );
                })
            );
        });

        self.addEventListener('activate', event => {
            event.waitUntil(
                caches.keys().then(keys => {
                    return Promise.all(
                        keys.filter(key => key !== CACHE_NAME).map(key => caches.delete(key))
                    );
                }).then(() => self.clients.claim())
            );
        });

        self.addEventListener('fetch', event => {
            if (event.request.method !== 'GET') return;
            const url = new URL(event.request.url);
            if (url.pathname.startsWith('/admin/') || url.pathname.startsWith('/assistant/ask/')) {
                return;
            }

            event.respondWith(
                fetch(event.request, { cache: 'no-cache' })
                    .then(networkResponse => {
                        return networkResponse;
                    })
                    .catch(() => {
                        return caches.match(event.request).then(cachedResponse => {
                            if (cachedResponse) return cachedResponse;
                            if (event.request.headers.get('accept') && event.request.headers.get('accept').includes('text/html')) {
                                return caches.match('/offline/');
                            }
                        });
                    })
            );
        });

        // Web Push Notification display
        self.addEventListener('push', event => {
            if (!event.data) return;
            try {
                const data = event.data.json();
                const options = {
                    body: data.body || 'New announcement from The Kharka Resort.',
                    icon: data.icon || '/static/icons/icon-192x192.png',
                    badge: '/static/icons/icon-72x72.png',
                    image: data.image || undefined,
                    data: { url: data.url || '/' },
                    vibrate: [100, 50, 100],
                    actions: [
                        { action: 'explore', title: 'View Update' },
                        { action: 'close', title: 'Dismiss' }
                    ]
                };
                event.waitUntil(
                    self.registration.showNotification(data.title || 'The Kharka Resort', options)
                );
            } catch (err) {
                console.error('Push error:', err);
            }
        });

        self.addEventListener('notificationclick', event => {
            event.notification.close();
            const destinationUrl = event.notification.data && event.notification.data.url ? event.notification.data.url : '/';
            event.waitUntil(
                clients.matchAll({ type: 'window' }).then(clientList => {
                    for (const client of clientList) {
                        if (client.url === destinationUrl && 'focus' in client) {
                            return client.focus();
                        }
                    }
                    if (clients.openWindow) {
                        return clients.openWindow(destinationUrl);
                    }
                })
            );
        });
        """
        response = HttpResponse(sw_script, content_type="application/javascript")
        response["Service-Worker-Allowed"] = "/"
        response["Cache-Control"] = "no-cache, no-store, must-revalidate"
        return response


class RobotsTxtView(TemplateView):
    def get(self, request, *args, **kwargs):
        content = "User-agent: *\nDisallow: /admin/\nDisallow: /notifications/\nDisallow: /assistant/ask/\n\nSitemap: " + request.build_absolute_uri("/sitemap.xml")
        return HttpResponse(content, content_type="text/plain")
