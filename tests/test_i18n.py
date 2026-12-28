from pathlib import Path

from django.conf import settings


def test_amharic_locale_catalog_is_configured():
    catalog = Path("locale/am/LC_MESSAGES/django.po")

    assert catalog.exists()
    assert catalog.resolve() in [
        (path / "am" / "LC_MESSAGES" / "django.po").resolve() for path in settings.LOCALE_PATHS
    ]
    assert "ተመዝገብ" in catalog.read_text(encoding="utf-8")
