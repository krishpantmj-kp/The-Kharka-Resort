from django.urls import path
from . import views

app_name = "dining"

urlpatterns = [
    path("", views.DiningMenuView.as_view(), name="menu"),
    path("menu/", views.DiningMenuView.as_view(), name="menu_direct"),
]

