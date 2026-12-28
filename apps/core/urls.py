from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("faq/", views.faq, name="faq"),
    path("about/", views.text_page, {"page": "about"}, name="about"),
    path("how-it-works/", views.text_page, {"page": "how-it-works"}, name="how_it_works"),
    path("contact/", views.text_page, {"page": "contact"}, name="contact"),
    path("terms/", views.text_page, {"page": "terms"}, name="terms"),
    path("privacy/", views.text_page, {"page": "privacy"}, name="privacy"),
]
