from django.urls import path
from . import views

app_name = "bookings"

urlpatterns = [
    path("inquire/", views.InquiryCreateView.as_view(), name="inquire"),
    path("success/", views.InquirySuccessView.as_view(), name="success"),
]
