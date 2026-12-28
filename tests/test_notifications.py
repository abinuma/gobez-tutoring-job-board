from datetime import date, timedelta
from decimal import Decimal
from unittest.mock import patch

import pytest
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from apps.applications.models import Application
from apps.core.models import Area, GradeLevel, Subject
from apps.notifications.models import AlertPreference, NotificationLog
from apps.notifications.tasks import send_application_status_email, send_job_alerts_for_tutor
from apps.tutors.models import TutorProfile
from apps.vacancies.models import Vacancy


@pytest.fixture
def notification_context(db):
    user = User.objects.create_user("alerts@example.com", "password")
    area = Area.objects.create(name_en="Bole")
    grade = GradeLevel.objects.create(name_en="Grade 10", order=10)
    subject = Subject.objects.create(name_en="Mathematics")
    tutor = TutorProfile.objects.create(
        user=user,
        full_name="Alert Tutor",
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
    tutor.subjects.add(subject)
    tutor.grade_levels.add(grade)
    vacancy = Vacancy.objects.create(
        title_en="Alert maths tutor",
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
        grade_level=grade,
    )
    vacancy.subjects.add(subject)
    preference = AlertPreference.objects.create(tutor=tutor)
    return user, tutor, vacancy, preference


@pytest.mark.django_db
def test_email_alerts_are_sent_once(notification_context):
    _, tutor, _, _ = notification_context

    with patch("apps.notifications.tasks.send_mail", return_value=1) as send_mail:
        assert send_job_alerts_for_tutor(tutor.id) == 1
        assert send_job_alerts_for_tutor(tutor.id) == 0

    assert send_mail.call_count == 1
    assert NotificationLog.objects.filter(tutor=tutor, channel="email", status="sent").count() == 1


@pytest.mark.django_db
def test_alert_settings_are_protected_and_saved(client, notification_context):
    user, _, _, _ = notification_context
    client.force_login(user)
    response = client.post(
        reverse("notifications:settings"), {"email_on": "", "telegram_on": "on", "sms_on": ""}
    )

    assert response.status_code == 302
    preference = AlertPreference.objects.get(tutor__user=user)
    assert preference.email_on is False
    assert preference.telegram_on is True


@pytest.mark.django_db
def test_application_status_email_uses_current_status(notification_context):
    user, tutor, vacancy, _ = notification_context
    application = Application.objects.create(vacancy=vacancy, tutor=tutor, status="shortlisted")

    with patch("apps.notifications.tasks.send_mail", return_value=1) as send_mail:
        assert send_application_status_email(application.pk) == "shortlisted"

    assert send_mail.call_args.kwargs["recipient_list"] == [user.email]
    assert "Shortlisted" in send_mail.call_args.kwargs["subject"]
