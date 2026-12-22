from django.test import TestCase, Client
from django.urls import reverse
from apps.core.models import ResortProfile, FAQ
from apps.accommodations.models import RoomCategory
from apps.facilities.models import Facility
from apps.bookings.models import Inquiry
from apps.assistant.models import KnowledgeItem
from apps.notifications.models import PushSubscription


class ResortCoreTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.resort = ResortProfile.get_solo()
        self.resort.name = "The Kharka Resort"
        self.resort.save()

    def test_homepage_loads(self):
        response = self.client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "The Kharka Resort")

    def test_about_page_loads(self):
        response = self.client.get(reverse("core:about"))
        self.assertEqual(response.status_code, 200)

    def test_contact_page_loads(self):
        response = self.client.get(reverse("core:contact"))
        self.assertEqual(response.status_code, 200)

    def test_manifest_and_sw(self):
        response_manifest = self.client.get(reverse("core:manifest"))
        self.assertEqual(response_manifest.status_code, 200)
        self.assertEqual(response_manifest["content-type"], "application/manifest+json")

        response_sw = self.client.get(reverse("core:service_worker"))
        self.assertEqual(response_sw.status_code, 200)
        self.assertEqual(response_sw["content-type"], "application/javascript")


class FacilityAndStatusTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.open_fac = Facility.objects.create(
            name="Garden Dining",
            slug="garden-dining",
            status=Facility.STATUS_AVAILABLE,
            tagline="Open Lawn"
        )
        self.upcoming_fac = Facility.objects.create(
            name="Swimming Pool",
            slug="swimming-pool",
            status=Facility.STATUS_UNDER_CONSTRUCTION,
            tagline="Pool Under Construction",
            construction_progress_note="Foundation complete"
        )

    def test_facility_list_and_upcoming_views(self):
        response = self.client.get(reverse("facilities:list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Garden Dining")
        self.assertContains(response, "Swimming Pool")

        response_up = self.client.get(reverse("facilities:upcoming"))
        self.assertEqual(response_up.status_code, 200)
        self.assertContains(response_up, "Swimming Pool")
        self.assertContains(response_up, "Under Construction")


class BookingInquiryTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_inquiry_submission(self):
        data = {
            "inquiry_type": Inquiry.TYPE_ROOM,
            "full_name": "Roshan Adhikari",
            "email": "roshan@example.com",
            "phone": "+977-9848000000",
            "room_category_preference": "Deluxe Cottage",
            "guest_count": 2,
            "message": "Looking for a quiet weekend stay."
        }
        response = self.client.post(reverse("bookings:inquire"), data, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Inquiry.objects.filter(email="roshan@example.com").exists())


class AssistantTests(TestCase):
    def setUp(self):
        self.client = Client()
        KnowledgeItem.objects.create(
            title="Pool Status",
            keywords="pool, swimming, swim",
            answer_text="The pool is under construction."
        )

    def test_assistant_response(self):
        import json
        response = self.client.post(
            reverse("assistant:ask"),
            data=json.dumps({"message": "Is the swimming pool open?"}),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("under construction", data["reply"].lower())
