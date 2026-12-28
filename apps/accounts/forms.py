from allauth.account.forms import SignupForm as AllauthSignupForm
from django import forms
from django.utils import timezone


class SignupForm(AllauthSignupForm):
    terms_accepted = forms.BooleanField(
        required=True,
        label="I agree to the Gobez Terms of Use.",
    )
    privacy_accepted = forms.BooleanField(
        required=True,
        label="I agree to the Gobez Privacy Notice.",
    )

    def save(self, request):
        user = super().save(request)
        now = timezone.now()
        user.terms_accepted_at = now
        user.privacy_accepted_at = now
        user.save(update_fields=["terms_accepted_at", "privacy_accepted_at"])
        return user
