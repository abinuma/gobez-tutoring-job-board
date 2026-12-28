import hashlib
import hmac
import secrets
from datetime import timedelta

from django.conf import settings
from django.utils import timezone


def create_telegram_link_token(preference):
    token = secrets.token_urlsafe(32)
    preference.telegram_link_token = token
    preference.telegram_link_expires_at = timezone.now() + timedelta(minutes=15)
    preference.save(update_fields=["telegram_link_token", "telegram_link_expires_at"])
    return token


def link_telegram_chat(preference, *, token, chat_id):
    if not preference.telegram_link_token or not preference.telegram_link_expires_at:
        return False
    if preference.telegram_link_expires_at < timezone.now():
        return False
    if not hmac.compare_digest(preference.telegram_link_token, token):
        return False
    preference.telegram_chat_id = str(chat_id)
    preference.telegram_link_token = ""
    preference.telegram_link_expires_at = None
    preference.telegram_on = True
    preference.save(
        update_fields=[
            "telegram_chat_id",
            "telegram_link_token",
            "telegram_link_expires_at",
            "telegram_on",
        ]
    )
    return True


class TelegramWebhookError(ValueError):
    pass


def validate_webhook_secret(request):
    received = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
    expected = getattr(settings, "TELEGRAM_WEBHOOK_SECRET", "")
    if not expected or not hmac.compare_digest(received, expected):
        raise TelegramWebhookError("Invalid Telegram webhook secret.")


def telegram_update_key(update):
    return hashlib.sha256(repr(sorted(update.items())).encode()).hexdigest()
