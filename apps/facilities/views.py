from django.views.generic import ListView, DetailView, TemplateView
from .models import Facility


class FacilityListView(ListView):
    model = Facility
    template_name = "facilities/facility_list.html"
    context_object_name = "facilities"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["available_facilities"] = Facility.objects.filter(status=Facility.STATUS_AVAILABLE)
        ctx["upcoming_facilities"] = Facility.objects.filter(
            status__in=[Facility.STATUS_UNDER_CONSTRUCTION, Facility.STATUS_PLANNED]
        )
        ctx["temp_facilities"] = Facility.objects.filter(
            status=Facility.STATUS_TEMPORARILY_UNAVAILABLE
        )
        return ctx


class UpcomingFacilitiesView(TemplateView):
    """
    Dedicated view for 'Coming Soon at The Kharka Resort'
    """
    template_name = "facilities/upcoming.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["under_construction"] = Facility.objects.filter(status=Facility.STATUS_UNDER_CONSTRUCTION)
        ctx["planned_projects"] = Facility.objects.filter(status=Facility.STATUS_PLANNED)
        return ctx


class FacilityDetailView(DetailView):
    model = Facility
    template_name = "facilities/facility_detail.html"
    context_object_name = "facility"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["other_facilities"] = Facility.objects.exclude(id=self.object.id)[:3]
        return ctx
