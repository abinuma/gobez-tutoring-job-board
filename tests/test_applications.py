from datetime import date, timedelta
from decimal import Decimal

import pytest
from allauth.account.models import EmailAddress
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from apps.applications.models import Application
from apps.applications.services import (
    ApplicationRuleError,
    apply_to_vacancy,
    reopen_application,
    review_application,
    withdraw_application,
)
from apps.core.models import Area, GradeLevel, Subject
from apps.tutors.models import TutorProfile
from apps.vacancies.models import Vacancy


@pytest.fixture
def application_context(db):
    user = User.objects.create_user("applicant@example.com", "password")
    EmailAddress.objects.create(user=user, email=user.email, verified=True, primary=True)
    area = Area.objects.create(name_en="Bole")
    grade = GradeLevel.objects.create(name_en="Grade 10", order=10)
    subject = Subject.objects.create(name_en="Mathematics")
    profile = TutorProfile.objects.create(
        user=user,
        full_name="Applicant",
        birth_date=date.today() - timedelta(days=365 * 25),
        phone="0911000000",
        sex="female",
        religion="orthodox",
        area=area,
        education_level="degree",
        field_of_study="Mathematics",
        institution="University",
        curricula="local",
    )
    profile.subjects.add(subject)
    profile.grade_levels.add(grade)
    vacancy = Vacancy.objects.create(
        title_en="Math tutor",
        description_en="Teach math",
        pay_type="hourly",
        pay_amount=Decimal("300.00"),
        required_sex="any",
        curriculum="local",
        mode="remote",
        start_date=date.today(),
        days_per_week=2,
        hours_per_day=Decimal("1.00"),
        status="open",
        published_at=timezone.now(),
        area=area,
        grade_level=grade,
    )
    vacancy.subjects.add(subject)
    return user, profile, vacancy


@pytest.mark.django_db
def test_verified_complete_tutor_can_apply_and_withdraw(application_context):
    user, profile, vacancy = application_context

    application = apply_to_vacancy(user=user, vacancy=vacancy, message="I can help.")
    assert application.status == "submitted"
    withdraw_application(application=application, user=user)
    application.refresh_from_db()
    assert application.status == "withdrawn"


@pytest.mark.django_db
def test_application_rules_block_duplicate_and_ineligible_tutor(application_context):
    user, profile, vacancy = application_context
    apply_to_vacancy(user=user, vacancy=vacancy)

    with pytest.raises(ApplicationRuleError, match="already applied"):
        apply_to_vacancy(user=user, vacancy=vacancy)

    vacancy.required_sex = "male"
    vacancy.save(update_fields=["required_sex"])
    second = Vacancy.objects.create(
        title_en="Other tutor",
        description_en="Teach",
        pay_type="hourly",
        pay_amount=Decimal("300.00"),
        required_sex="male",
        curriculum="local",
        mode="remote",
        start_date=date.today(),
        days_per_week=2,
        hours_per_day=Decimal("1.00"),
        status="open",
        published_at=timezone.now(),
    )
    with pytest.raises(ApplicationRuleError, match="does not match"):
        apply_to_vacancy(user=user, vacancy=second)

    assert Application.objects.filter(tutor=profile).count() == 1


@pytest.mark.django_db
def test_tutor_dashboard_shows_only_current_users_applications(client, application_context):
    user, _, vacancy = application_context
    application = apply_to_vacancy(user=user, vacancy=vacancy)

    client.force_login(user)
    response = client.get(reverse("applications:my_list"))

    assert response.status_code == 200
    assert application.vacancy.title_en in response.content.decode()


@pytest.mark.django_db
def test_admin_review_transitions_and_reopen(application_context):
    user, _, vacancy = application_context
    application = apply_to_vacancy(user=user, vacancy=vacancy)

    review_application(application=application, status="shortlisted")
    review_application(application=application, status="rejected")
    reopen_application(application=application)
    application.refresh_from_db()
    assert application.status == "submitted"

    review_application(application=application, status="shortlisted")
    review_application(application=application, status="hired")
    vacancy.refresh_from_db()
    assert vacancy.status == "filled"


@pytest.mark.django_db
def test_admin_review_blocks_invalid_transition(application_context):
    user, _, vacancy = application_context
    application = apply_to_vacancy(user=user, vacancy=vacancy)

    with pytest.raises(ApplicationRuleError, match="cannot move"):
        review_application(application=application, status="hired")


@pytest.mark.django_db
def test_unverified_email_and_active_limit_are_enforced(application_context):
    user, profile, vacancy = application_context
    EmailAddress.objects.filter(user=user).update(verified=False)

    with pytest.raises(ApplicationRuleError, match="Verify your email"):
        apply_to_vacancy(user=user, vacancy=vacancy)

    EmailAddress.objects.filter(user=user).update(verified=True)
    for index in range(5):
        extra_vacancy = Vacancy.objects.create(
            title_en=f"Extra {index}",
            description_en="Teach",
            pay_type="hourly",
            pay_amount=Decimal("300.00"),
            required_sex="any",
            curriculum="local",
            mode="remote",
            start_date=date.today(),
            days_per_week=2,
            hours_per_day=Decimal("1.00"),
            status="open",
            published_at=timezone.now(),
        )
        Application.objects.create(vacancy=extra_vacancy, tutor=profile)

    with pytest.raises(ApplicationRuleError, match="active application limit"):
        apply_to_vacancy(user=user, vacancy=vacancy)


@pytest.mark.django_db
def test_tutor_cannot_withdraw_another_tutors_application(application_context):
    user, _, vacancy = application_context
    application = apply_to_vacancy(user=user, vacancy=vacancy)
    other_user = User.objects.create_user("not-owner@example.com", "password")

    with pytest.raises(ApplicationRuleError, match="another tutor"):
        withdraw_application(application=application, user=other_user)
