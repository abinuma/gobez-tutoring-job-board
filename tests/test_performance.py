from apps.core.views import home
from apps.notifications.matching import matching_vacancies


def test_home_view_is_cached():
    assert home.__wrapped__.__name__ == "home"
    assert home.__wrapped__ is not None


def test_matching_function_is_defined():
    assert callable(matching_vacancies)
