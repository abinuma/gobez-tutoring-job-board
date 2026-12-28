import pytest
from django.urls import reverse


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
