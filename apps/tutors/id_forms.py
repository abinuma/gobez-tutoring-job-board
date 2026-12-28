from django import forms

from .models import IDVerification
from .validators import validate_profile_photo


class IDVerificationForm(forms.ModelForm):
    id_number = forms.CharField(max_length=100, strip=True)

    class Meta:
        model = IDVerification
        fields = ("id_number", "front_image", "back_image")
        widgets = {
            "front_image": forms.ClearableFileInput(attrs={"accept": ".jpg,.jpeg,.png"}),
            "back_image": forms.ClearableFileInput(attrs={"accept": ".jpg,.jpeg,.png"}),
        }

    def clean_front_image(self):
        image = self.cleaned_data["front_image"]
        validate_profile_photo(image)
        return image

    def clean_back_image(self):
        image = self.cleaned_data["back_image"]
        validate_profile_photo(image)
        return image
