import pytest
from django.urls import reverse

from apps.core.models import Area, GradeLevel, Subject


@pytest.mark.django_db
def test_auth_pages_use_shared_layout(client):
    response = client.get(reverse("account_login"))

    assert response.status_code == 200
    content = response.content.decode()
    assert 'class="site-header"' in content
    assert 'class="site-footer"' in content
    assert 'href="/static/css/app.css"' in content
    assert "data-theme-toggle" in content
    assert 'localStorage.getItem("gobez-theme")' in content
    assert 'data-language="am"' in content
    assert 'src="/static/js/language.js"' in content
    assert "Noto+Sans+Ethiopic" in content


@pytest.mark.django_db
def test_public_pages_are_available(client):
    for name in (
        "core:home",
        "core:about",
        "core:how_it_works",
        "core:faq",
        "core:contact",
        "core:terms",
        "core:privacy",
    ):
        response = client.get(reverse(name))

        assert response.status_code == 200
        assert 'class="site-header"' in response.content.decode()


@pytest.mark.django_db
def test_seed_command_creates_lookup_data():
    from django.core.management import call_command

    call_command("seed_data")

    assert Subject.objects.count() == 6
    assert Area.objects.count() == 4
    assert GradeLevel.objects.count() == 6
