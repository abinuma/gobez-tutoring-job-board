import pytest
from allauth.account.models import EmailAddress
from django.core import mail
from django.core.management import call_command
from django.urls import reverse
from django_otp.plugins.otp_totp.models import TOTPDevice

from apps.accounts.models import User


@pytest.mark.django_db
def test_auth_pages_are_available(client):
    assert client.get(reverse("account_login")).status_code == 200
    assert client.get(reverse("account_signup")).status_code == 200
    assert client.get(reverse("account_reset_password")).status_code == 200


@pytest.mark.django_db
def test_signup_creates_unverified_email_account(client, settings):
    settings.EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"

    response = client.post(
        reverse("account_signup"),
        {
            "email": "new-tutor@example.com",
            "password1": "A-strong-password-123",
            "password2": "A-strong-password-123",
            "terms_accepted": "on",
            "privacy_accepted": "on",
        },
    )

    assert response.status_code == 302
    user = User.objects.get(email="new-tutor@example.com")
    assert EmailAddress.objects.get(user=user).verified is False
    assert user.terms_accepted_at is not None
    assert user.privacy_accepted_at is not None
    assert len(mail.outbox) == 1


@pytest.mark.django_db
def test_unverified_user_cannot_log_in(client):
    User.objects.create_user("unverified@example.com", "A-strong-password-123")

    response = client.post(
        reverse("account_login"),
        {"login": "unverified@example.com", "password": "A-strong-password-123"},
    )

    assert response.status_code == 302
    assert response.url == reverse("account_email_verification_sent")
    assert "_auth_user_id" not in client.session


@pytest.mark.django_db
def test_admin_totp_provisioning_command(capsys):
    user = User.objects.create_superuser("admin@example.com", "A-strong-password-123")

    call_command("create_admin_totp", user.email)

    device = TOTPDevice.objects.get(user=user)
    assert device.confirmed is True
    assert "otpauth://totp/Gobez:admin@example.com" in capsys.readouterr().out


@pytest.mark.django_db
def test_admin_login_page_is_available(client):
    response = client.get("/admin/login/")

    assert response.status_code == 200
