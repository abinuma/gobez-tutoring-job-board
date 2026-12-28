from datetime import date, timedelta

import pytest
from django.core.management import call_command

from apps.accounts.models import User
from apps.core.models import Area, GradeLevel, Subject
from apps.tutors.forms import TutorProfileForm
from apps.tutors.models import TutorProfile


@pytest.fixture
def lookup_data(db):
    call_command("seed_data", verbosity=0)
    return {
        "area": Area.objects.get(name_en="Bole"),
        "subjects": list(Subject.objects.all()[:2]),
        "grade_levels": list(GradeLevel.objects.all()[:2]),
    }


@pytest.mark.django_db
def test_complete_profile_reports_100_percent(lookup_data):
    user = User.objects.create_user("tutor@example.com", "password")
    profile = TutorProfile.objects.create(
        user=user,
        full_name="Test Tutor",
        birth_date=date.today() - timedelta(days=365 * 25),
        phone="0911000000",
        sex="female",
        religion="orthodox",
        area=lookup_data["area"],
        education_level="degree",
        field_of_study="Physics",
        institution="Addis Ababa University",
        curricula="local",
    )
    profile.subjects.set(lookup_data["subjects"])
    profile.grade_levels.set(lookup_data["grade_levels"])

    assert profile.completion_percentage == 100
    assert profile.is_complete is True


@pytest.mark.django_db
def test_profile_form_rejects_underage_tutor(lookup_data):
    form = TutorProfileForm(
        data={
            "full_name": "Young Tutor",
            "birth_date": date.today() - timedelta(days=365 * 17),
            "phone": "0911000000",
            "sex": "female",
            "religion": "orthodox",
            "area": lookup_data["area"].pk,
            "education_level": "student",
            "field_of_study": "Physics",
            "institution": "School",
            "experience_years": 0,
            "curricula": "local",
            "accepts_remote": False,
            "subjects": [subject.pk for subject in lookup_data["subjects"]],
            "grade_levels": [grade.pk for grade in lookup_data["grade_levels"]],
        }
    )

    assert form.is_valid() is False
    assert "birth_date" in form.errors
