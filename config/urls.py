from django.urls import include, path

from apps.accounts import admin as accounts_admin  # noqa: F401
from apps.accounts.admin_site import admin_site

urlpatterns = [
    path("i18n/", include("django.conf.urls.i18n")),
    path("admin/", admin_site.urls),
    path("accounts/", include("allauth.urls")),
    path("vacancies/", include("apps.vacancies.urls")),
    path("applications/", include("apps.applications.urls")),
    path("notifications/", include("apps.notifications.urls")),
    path("", include("apps.core.urls")),
]
