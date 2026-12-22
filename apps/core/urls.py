from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("about/", views.AboutView.as_view(), name="about"),
    path("events/", views.EventsView.as_view(), name="events"),
    path("offers/", views.OffersView.as_view(), name="offers"),
    path("gallery/", views.GalleryView.as_view(), name="gallery"),
    path("contact/", views.ContactView.as_view(), name="contact"),
    path("faq/", views.FAQView.as_view(), name="faq"),
    path("privacy-policy/", views.PrivacyPolicyView.as_view(), name="privacy"),
    path("terms-and-conditions/", views.TermsConditionsView.as_view(), name="terms"),
    path("reviews/submit/", views.SubmitReviewView.as_view(), name="submit_review"),
    
    # PWA specific endpoints
    path("manifest.webmanifest", views.ManifestView.as_view(), name="manifest"),
    path("sw.js", views.ServiceWorkerView.as_view(), name="service_worker"),
    path("offline/", views.OfflineView.as_view(), name="offline"),
    path("robots.txt", views.RobotsTxtView.as_view(), name="robots_txt"),
]
