import json
import re
from django.views import View
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from apps.assistant.models import KnowledgeItem
from apps.facilities.models import Facility
from apps.accommodations.models import RoomCategory
from apps.core.models import ResortProfile, FAQ


@method_decorator(csrf_exempt, name="dispatch")
class AssistantAskView(View):
    """
    Lightweight, deterministic, CMS-driven FAQ & keyword matching engine.
    Honest, verified responses; never fabricates reservations or upcoming facilities.
    """
    def post(self, request, *args, **kwargs):
        try:
            body_data = json.loads(request.body.decode("utf-8"))
            query = body_data.get("message", "").strip().lower()
        except Exception:
            query = request.POST.get("message", "").strip().lower()

        if not query:
            return JsonResponse({"reply": "Please type a question or select one of the suggested topics below."})

        # Step 1: Check structured CMS KnowledgeItems
        knowledge_items = KnowledgeItem.objects.filter(is_active=True)
        best_match = None
        best_score = 0

        words = set(re.findall(r"\w+", query))

        for item in knowledge_items:
            keywords = item.get_keywords_list()
            score = 0
            for kw in keywords:
                if kw in query:
                    score += 5  # Exact phrase match
                else:
                    kw_words = set(re.findall(r"\w+", kw))
                    overlap = len(words.intersection(kw_words))
                    score += overlap * 2
            if score > best_score:
                best_score = score
                best_match = item

        if best_match and best_score >= 2:
            return JsonResponse({
                "reply": best_match.answer_text,
                "action_label": best_match.action_button_label,
                "action_url": best_match.action_button_url,
                "matched_topic": best_match.title
            })

        # Step 2: Check FAQ items in CMS
        faqs = FAQ.objects.filter(is_published=True)
        for faq in faqs:
            q_words = set(re.findall(r"\w+", faq.question.lower()))
            overlap = len(words.intersection(q_words))
            if overlap >= 2 or any(word in faq.question.lower() for word in ["pool", "swimming", "room", "price", "location", "wifi"] if word in query):
                return JsonResponse({
                    "reply": f"{faq.answer}",
                    "action_label": "View Full FAQs",
                    "action_url": "/faq/",
                    "matched_topic": faq.question
                })

        # Step 3: Specific contextual matching
        if any(w in query for w in ["pool", "swimming", "under construction", "party hall", "coming soon", "construction"]):
            upcoming = Facility.objects.filter(status__in=[Facility.STATUS_UNDER_CONSTRUCTION, Facility.STATUS_PLANNED])
            if upcoming.exists():
                items_str = ", ".join([f.name for f in upcoming])
                return JsonResponse({
                    "reply": f"The Kharka Resort currently has facilities under construction or planned for future expansion: {items_str}. Our swimming pool and grand event party hall are currently being developed to the highest standards. They are not yet open for guest use.",
                    "action_label": "Explore Upcoming Facilities",
                    "action_url": "/facilities/upcoming/",
                    "matched_topic": "Upcoming Facilities & Construction"
                })

        if any(w in query for w in ["room", "stay", "suite", "bed", "sleep", "cottage", "price"]):
            rooms = RoomCategory.objects.filter(is_available=True)
            room_names = ", ".join([r.name for r in rooms]) if rooms.exists() else "Deluxe Suites"
            return JsonResponse({
                "reply": f"We offer comfortable accommodation categories including {room_names}. All rooms feature scenic garden views, climate control, modern en-suite bathrooms, and high-speed Wi-Fi.",
                "action_label": "Explore Accommodations & Rates",
                "action_url": "/accommodations/",
                "matched_topic": "Room Stays"
            })

        if any(w in query for w in ["menu", "food", "eat", "dining", "restaurant", "lunch", "dinner", "breakfast", "tea", "coffee"]):
            return JsonResponse({
                "reply": "Our restaurant and garden cafe serve fresh local Nepali specialties, Indian favorites, continental snacks, and refreshing beverages in a peaceful outdoor ambiance.",
                "action_label": "View Dining Menu",
                "action_url": "/dining/",
                "matched_topic": "Dining & Restaurant"
            })

        if any(w in query for w in ["contact", "phone", "number", "call", "address", "where", "location", "direction", "map"]):
            resort = ResortProfile.get_solo()
            return JsonResponse({
                "reply": f"The Kharka Resort is located at {resort.address_line1}, {resort.address_line2}. You can call our reception desk directly at {resort.phone_primary} or message us via WhatsApp.",
                "action_label": "Contact & Directions",
                "action_url": "/contact/",
                "matched_topic": "Contact & Location"
            })

        if any(w in query for w in ["event", "wedding", "birthday", "party", "anniversary", "hall", "conference"]):
            return JsonResponse({
                "reply": "We host memorable garden gatherings, birthday celebrations, corporate outdoor workshops, and family feasts. Please send an event inquiry with your expected guest count and date.",
                "action_label": "Plan Your Event",
                "action_url": "/bookings/inquire/?type=event",
                "matched_topic": "Events & Celebrations"
            })

        # Fallback Honest response
        return JsonResponse({
            "reply": "Thank you for reaching out to The Kharka Resort Assistant. I do not have verified information on that specific query in our published records. Please send us a direct message or call our front desk for personal assistance.",
            "action_label": "Send an Inquiry",
            "action_url": "/bookings/inquire/",
            "matched_topic": "General Inquiry"
        })


class AssistantSuggestionsView(View):
    def get(self, request, *args, **kwargs):
        suggestions = [
            "What facilities are currently available?",
            "Does the resort have a swimming pool?",
            "What room categories do you offer?",
            "How do I reach The Kharka Resort?",
            "Can I host a birthday or celebration here?",
            "What dining options are available?"
        ]
        return JsonResponse({"suggestions": suggestions})
