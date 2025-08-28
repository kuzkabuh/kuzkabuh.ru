from django.urls import path
from . import views

app_name = "pricing"

urlpatterns = [
    path("", views.pricing_page, name="index"),
    path("calc/", views.calc, name="calc"),
]
