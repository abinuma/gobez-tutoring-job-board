from django import forms

from .models import AlertPreference


class AlertPreferenceForm(forms.ModelForm):
    class Meta:
        model = AlertPreference
        fields = ("email_on", "telegram_on", "sms_on")
