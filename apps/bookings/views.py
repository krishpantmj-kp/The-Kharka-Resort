from django.views.generic import CreateView, TemplateView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Inquiry
from .forms import InquiryForm


class InquiryCreateView(CreateView):
    model = Inquiry
    form_class = InquiryForm
    template_name = "bookings/inquire.html"
    success_url = reverse_lazy("bookings:success")

    def get_initial(self):
        initial = super().get_initial()
        inquiry_type = self.request.GET.get("type")
        room_pref = self.request.GET.get("room")
        facility_pref = self.request.GET.get("facility")
        
        if inquiry_type in dict(Inquiry.INQUIRY_TYPES):
            initial["inquiry_type"] = inquiry_type
        if room_pref:
            initial["room_category_preference"] = room_pref
        if facility_pref:
            initial["facility_interest"] = facility_pref
        return initial

    def form_valid(self, form):
        # Capture client IP address safely
        x_forwarded_for = self.request.META.get("HTTP_X_FORWARDED_FOR")
        if x_forwarded_for:
            ip = x_forwarded_for.split(",")[0]
        else:
            ip = self.request.META.get("REMOTE_ADDR")
        form.instance.ip_address = ip
        response = super().form_valid(form)
        messages.success(
            self.request,
            f"Thank you, {form.instance.full_name}! Your inquiry (Reference #{self.object.id}) has been received. Our reservations desk will review and contact you shortly."
        )
        return response


class InquirySuccessView(TemplateView):
    template_name = "bookings/success.html"
