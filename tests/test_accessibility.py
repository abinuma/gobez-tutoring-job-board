from django.urls import reverse


def test_shared_layout_has_keyboard_skip_link(client):
    response = client.get(reverse("core:home"))

    assert response.status_code == 200
    content = response.content.decode()
    assert 'href="#main-content"' in content
    assert 'id="main-content"' in content
