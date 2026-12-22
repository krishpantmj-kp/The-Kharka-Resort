from django import forms
from .models import Inquiry


class InquiryForm(forms.ModelForm):
    # Spam honeypot field
    resort_security_check = forms.CharField(
        required=False,
        widget=forms.HiddenInput(attrs={"autocomplete": "off"}),
        label="Do not fill this field"
    )

    class Meta:
        model = Inquiry
        fields = [
            "inquiry_type",
            "full_name",
            "email",
            "phone",
            "room_category_preference",
            "check_in_date",
            "check_out_date",
            "guest_count",
            "event_type",
            "facility_interest",
            "message",
        ]
        widgets = {
            "inquiry_type": forms.Select(attrs={"class": "form-select", "id": "id_inquiry_type"}),
            "full_name": forms.TextInput(attrs={"class": "form-input", "placeholder": "Your full name", "required": "required"}),
            "email": forms.EmailInput(attrs={"class": "form-input", "placeholder": "your.email@example.com", "required": "required"}),
            "phone": forms.TextInput(attrs={"class": "form-input", "placeholder": "+977-98XXXXXXXX", "required": "required"}),
            "room_category_preference": forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. Deluxe Suite"}),
            "check_in_date": forms.DateInput(attrs={"class": "form-input", "type": "date"}),
            "check_out_date": forms.DateInput(attrs={"class": "form-input", "type": "date"}),
            "guest_count": forms.NumberInput(attrs={"class": "form-input", "min": "1", "max": "500", "placeholder": "2"}),
            "event_type": forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. Wedding, Birthday, Corporate Retreat"}),
            "facility_interest": forms.TextInput(attrs={"class": "form-input", "placeholder": "e.g. Swimming Pool update alert"}),
            "message": forms.Textarea(attrs={"class": "form-textarea", "rows": 4, "placeholder": "Please tell us your specific dates, preferences, or questions..."}),
        }

    def clean(self):
        cleaned_data = super().clean()
        honeypot = cleaned_data.get("resort_security_check")
        if honeypot:
            raise forms.ValidationError("Spam submission rejected.")
            
        check_in = cleaned_data.get("check_in_date")
        check_out = cleaned_data.get("check_out_date")
        if check_in and check_out and check_out <= check_in:
            self.add_error("check_out_date", "Check-out date must be after check-in date.")
        return cleaned_data
