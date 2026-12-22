from django.views.generic import ListView, DetailView
from .models import RoomCategory


class RoomListView(ListView):
    model = RoomCategory
    template_name = "accommodations/room_list.html"
    context_object_name = "rooms"

    def get_queryset(self):
        return RoomCategory.objects.all()


class RoomDetailView(DetailView):
    model = RoomCategory
    template_name = "accommodations/room_detail.html"
    context_object_name = "room"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["other_rooms"] = RoomCategory.objects.exclude(id=self.object.id)[:3]
        return ctx
