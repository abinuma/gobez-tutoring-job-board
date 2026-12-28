from datetime import timedelta

import pytest
from django.test import RequestFactory
from django.utils import timezone

from apps.accounts.models import User
from apps.core.models import Area
from apps.notifications.channels.telegram import create_telegram_link_token, link_telegram_chat
from apps.notifications.models import AlertPreference
from apps.notifications.views import telegram_webhook
from apps.tutors.models import TutorProfile


@pytest.fixture
def telegram_preference(db):
    user = User.objects.create_user("telegram@example.com", "password")
    area = Area.objects.create(name_en="Bole")
    tutor = TutorProfile.objects.create(
        user=user,
        full_name="Telegram Tutor",
        birth_date="1990-01-01",
        phone="0911000000",
        sex="female",
        religion="orthodox",
        area=area,
        education_level="degree",
        field_of_study="Math",
        institution="University",
        curricula="local",
    )
    return AlertPreference.objects.create(tutor=tutor)


@pytest.mark.django_db
def test_telegram_token_is_one_time_and_expires(telegram_preference):
    token = create_telegram_link_token(telegram_preference)
    assert link_telegram_chat(telegram_preference, token=token, chat_id="123") is True
    telegram_preference.refresh_from_db()
    assert telegram_preference.telegram_chat_id == "123"
    assert link_telegram_chat(telegram_preference, token=token, chat_id="456") is False

    telegram_preference.telegram_link_token = "expired"
    telegram_preference.telegram_link_expires_at = timezone.now() - timedelta(minutes=1)
    telegram_preference.save()
    assert link_telegram_chat(telegram_preference, token="expired", chat_id="789") is False


@pytest.mark.django_db
def test_telegram_webhook_requires_secret(client, settings):
    settings.TELEGRAM_WEBHOOK_SECRET = "secret"
    factory = RequestFactory()
    request = factory.post(
        "/notifications/telegram/webhook/", data="{}", content_type="application/json"
    )

    assert telegram_webhook(request).status_code == 403
    request = factory.post(
        "/notifications/telegram/webhook/",
        data="{}",
        content_type="application/json",
        headers={"X-Telegram-Bot-Api-Secret-Token": "secret"},
    )
    assert telegram_webhook(request).status_code == 200
