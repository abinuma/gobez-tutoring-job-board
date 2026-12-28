from datetime import date, timedelta
from decimal import Decimal

import pytest
from django.urls import reverse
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


@pytest.mark.django_db
def test_public_list_and_detail_hide_draft(client, vacancy_lookup_data):
    area, grade, subject = vacancy_lookup_data
    vacancy = Vacancy.objects.create(
        title_en="Public maths tutor",
        description_en="Teach maths",
        pay_type="hourly",
        pay_amount=Decimal("300.00"),
        required_sex="any",
        curriculum="local",
        mode="remote",
        start_date=date.today() + timedelta(days=7),
        days_per_week=2,
        hours_per_day=Decimal("1.50"),
        status="open",
        published_at=timezone.now(),
        area=area,
        grade_level=grade,
    )
    vacancy.subjects.add(subject)
    draft = Vacancy.objects.create(
        title_en="Secret draft",
        description_en="Do not show",
        pay_type="hourly",
        pay_amount=Decimal("1.00"),
        required_sex="any",
        curriculum="local",
        mode="remote",
        start_date=date.today(),
        days_per_week=1,
        hours_per_day=Decimal("1.00"),
    )

    list_response = client.get(reverse("vacancies:list"))
    detail_response = client.get(reverse("vacancies:detail", args=[vacancy.pk]))

    assert list_response.status_code == 200
    assert "Public maths tutor" in list_response.content.decode()
    assert "Secret draft" not in list_response.content.decode()
    assert detail_response.status_code == 200
    assert client.get(reverse("vacancies:detail", args=[draft.pk])).status_code == 404


@pytest.mark.django_db
def test_vacancy_filters_and_htmx_partial(client, vacancy_lookup_data):
    area, grade, subject = vacancy_lookup_data
    other_subject = Subject.objects.create(name_en="English")
    common = {
        "description_en": "Teach",
        "pay_type": "hourly",
        "pay_amount": Decimal("300.00"),
        "required_sex": "any",
        "curriculum": "local",
        "mode": "remote",
        "start_date": date.today(),
        "days_per_week": 2,
        "hours_per_day": Decimal("1.00"),
        "status": "open",
        "published_at": timezone.now(),
        "area": area,
        "grade_level": grade,
    }
    maths = Vacancy.objects.create(title_en="Maths online", **common)
    maths.subjects.add(subject)
    english = Vacancy.objects.create(title_en="English online", **common)
    english.subjects.add(other_subject)

    response = client.get(
        reverse("vacancies:list"), {"subject": subject.pk}, HTTP_HX_REQUEST="true"
    )

    assert response.status_code == 200
    content = response.content.decode()
    assert "Maths online" in content
    assert "English online" not in content
    assert "filter-card" not in content
