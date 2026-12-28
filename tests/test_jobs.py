from pathlib import Path


def test_celery_configuration_is_declared():
    celery_file = Path("config/celery.py").read_text()

    assert 'Celery("gobez")' in celery_file
    assert "autodiscover_tasks" in celery_file
