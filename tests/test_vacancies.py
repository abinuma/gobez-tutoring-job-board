from datetime import date, timedelta
from decimal import Decimal

import pytest
from django.utils import timezone

from apps.core.models import Area, GradeLevel, Subject
from apps.vacancies.models import Vacancy


@pytest.fixture
def vacancy_lookup_data(db):
    area = Area.objects.create(name_en="Bole")
    grade = GradeLevel.objects.create(name_en="Grade 10", order=10)
    subject = Subject.objects.create(name_en="Mathematics")
    return area, grade, subject


@pytest.mark.django_db
def test_public_queryset_excludes_drafts_and_future_vacancies(vacancy_lookup_data):
    area, grade, subject = vacancy_lookup_data
    base = {
        "title_en": "Physics tutor",
        "description_en": "Teach physics",
        "pay_type": "hourly",
        "pay_amount": Decimal("450.00"),
        "required_sex": "any",
        "curriculum": "local",
        "mode": "in_person",
        "area": area,
        "grade_level": grade,
        "start_date": date.today() + timedelta(days=7),
        "days_per_week": 3,
        "hours_per_day": Decimal("2.00"),
    }
    draft = Vacancy.objects.create(**base)
    draft.subjects.add(subject)
    future_data = {
        **base,
        "status": "open",
        "published_at": timezone.now() + timedelta(days=1),
        "title_en": "Future",
    }
    future = Vacancy.objects.create(**future_data)
    future.subjects.add(subject)
    public_data = {**base, "status": "open", "published_at": timezone.now(), "title_en": "Public"}
    public = Vacancy.objects.create(**public_data)
    public.subjects.add(subject)

    assert list(Vacancy.objects.public()) == [public]
