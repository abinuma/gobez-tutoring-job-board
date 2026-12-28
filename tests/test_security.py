from pathlib import Path


def test_production_settings_enable_transport_security():
    content = Path("config/settings/prod.py").read_text()

    assert "SECURE_SSL_REDIRECT = True" in content
    assert "SESSION_COOKIE_SECURE = True" in content
    assert "CSRF_COOKIE_SECURE = True" in content
    assert "SECURE_HSTS_PRELOAD = True" in content
