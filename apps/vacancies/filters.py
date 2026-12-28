from django import forms

from apps.core.models import Area, Subject


class VacancyFilterForm(forms.Form):
    q = forms.CharField(required=False, label="Search")
    area = forms.ModelChoiceField(
        queryset=Area.objects.none(), required=False, empty_label="All areas"
    )
    subject = forms.ModelChoiceField(
        queryset=Subject.objects.none(), required=False, empty_label="All subjects"
    )
    mode = forms.ChoiceField(
        choices=[("", "Any mode"), ("in_person", "In person"), ("remote", "Remote")], required=False
    )
    curriculum = forms.ChoiceField(
        choices=[("", "Any curriculum"), ("local", "Local"), ("international", "International")],
        required=False,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["area"].queryset = Area.objects.filter(is_active=True)
        self.fields["subject"].queryset = Subject.objects.filter(is_active=True)
