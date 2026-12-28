from datetime import date, timedelta
from decimal import Decimal

import pytest
from django.utils import timezone

from apps.accounts.models import User
from apps.core.models import Area, GradeLevel, Subject
from apps.notifications.matching import matching_vacancies, vacancy_matches_profile
from apps.tutors.models import TutorProfile
from apps.vacancies.models import Vacancy


@pytest.mark.django_db
def test_matching_rules_cover_subject_area_and_remote():
    area = Area.objects.create(name_en="Bole")
    other_area = Area.objects.create(name_en="CMC")
    grade = GradeLevel.objects.create(name_en="Grade 10", order=10)
    subject = Subject.objects.create(name_en="Mathematics")
    user = User.objects.create_user("matching@example.com", "password")
    profile = TutorProfile.objects.create(
        user=user,
        full_name="Matching Tutor",
        birth_date=date.today() - timedelta(days=365 * 25),
        phone="0911000000",
        sex="female",
        religion="orthodox",
        area=area,
        education_level="degree",
        field_of_study="Mathematics",
        institution="University",
        curricula="local",
        accepts_remote=True,
    )
    profile.subjects.add(subject)
    profile.grade_levels.add(grade)
    common = {
        "description_en": "Teach",
        "pay_type": "hourly",
        "pay_amount": Decimal("300.00"),
        "required_sex": "any",
        "curriculum": "local",
        "start_date": date.today(),
        "days_per_week": 2,
        "hours_per_day": Decimal("1.00"),
        "status": "open",
        "published_at": timezone.now(),
        "grade_level": grade,
    }
    local = Vacancy.objects.create(title_en="Local", mode="in_person", area=area, **common)
    local.subjects.add(subject)
    remote = Vacancy.objects.create(title_en="Remote", mode="remote", **common)
    remote.subjects.add(subject)
    wrong_area = Vacancy.objects.create(
        title_en="Wrong area", mode="in_person", area=other_area, **common
    )
    wrong_area.subjects.add(subject)

    assert vacancy_matches_profile(profile, local) is True
    assert vacancy_matches_profile(profile, remote) is True
    assert vacancy_matches_profile(profile, wrong_area) is False
    assert {vacancy.title_en for vacancy in matching_vacancies(profile)} == {"Local", "Remote"}
