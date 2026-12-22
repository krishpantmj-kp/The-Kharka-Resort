from django.views.generic import TemplateView
from .models import MenuCategory, MenuItem


class DiningMenuView(TemplateView):
    template_name = "dining/menu.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["categories"] = MenuCategory.objects.filter(is_active=True).prefetch_related("items")
        ctx["chef_specials"] = MenuItem.objects.filter(is_chef_special=True, is_available=True)
        return ctx
