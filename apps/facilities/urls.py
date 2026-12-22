from django.urls import path
from . import views

app_name = "facilities"

urlpatterns = [
    path("", views.FacilityListView.as_view(), name="list"),
    path("upcoming/", views.UpcomingFacilitiesView.as_view(), name="upcoming"),
    path("<slug:slug>/", views.FacilityDetailView.as_view(), name="detail"),
]
