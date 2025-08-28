from django.urls import path
from . import views

app_name = "legal"

urlpatterns = [
    path("policy/", views.policy, name="policy"),
    path("consent/", views.consent, name="consent"),
    path("offer/", views.offer, name="offer"),
    path("contract/", views.contract_form, name="contract_form"),
    path("contract/download/<int:pk>/", views.contract_download, name="contract_download"),
]
