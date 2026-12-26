import pytest

from apps.accounts.models import User


@pytest.mark.django_db
def test_user_uses_email_as_login():
    user = User.objects.create_user("Tutor@example.com", "password")

    assert user.email == "Tutor@example.com"
    assert user.check_password("password")
    assert user.USERNAME_FIELD == "email"
