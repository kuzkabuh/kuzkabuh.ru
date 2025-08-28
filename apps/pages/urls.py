from django.urls import path
from . import views

app_name = "pages"

urlpatterns = [
    path("", views.home, name="home"),
    path("services/", views.services, name="services"),
    path("contacts/", views.contacts, name="contacts"),
    path("about/", views.about, name="about"),
    path("faq/", views.faq, name="faq"),
]
