from django.urls import include, path

from apps.accounts import admin as accounts_admin  # noqa: F401
from apps.accounts.admin_site import admin_site

urlpatterns = [
    path("admin/", admin_site.urls),
    path("accounts/", include("allauth.urls")),
    path("", include("apps.core.urls")),
]
