from django.urls import path
from . import views

app_name = "accommodations"

urlpatterns = [
    path("", views.RoomListView.as_view(), name="list"),
    path("<slug:slug>/", views.RoomDetailView.as_view(), name="detail"),
]
