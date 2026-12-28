from datetime import date

from django import forms

from .models import TutorProfile


class TutorProfileForm(forms.ModelForm):
    class Meta:
        model = TutorProfile
        fields = (
            "full_name",
            "birth_date",
            "phone",
            "sex",
            "religion",
            "area",
            "education_level",
            "field_of_study",
            "institution",
            "experience_years",
            "experience_details",
            "subjects",
            "grade_levels",
            "curricula",
            "accepts_remote",
            "photo",
            "cv",
        )
        widgets = {
            "birth_date": forms.DateInput(attrs={"type": "date"}),
            "phone": forms.TextInput(attrs={"type": "tel", "autocomplete": "tel"}),
            "experience_details": forms.Textarea(attrs={"rows": 4}),
            "subjects": forms.CheckboxSelectMultiple,
            "grade_levels": forms.CheckboxSelectMultiple,
        }

    def clean_birth_date(self):
        birth_date = self.cleaned_data["birth_date"]
        today = date.today()
        age = (
            today.year
            - birth_date.year
            - ((today.month, today.day) < (birth_date.month, birth_date.day))
        )
        if age < 18:
            raise forms.ValidationError("Tutors must be at least 18 years old.")
        return birth_date
