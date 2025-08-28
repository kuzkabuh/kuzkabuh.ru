from django import forms
from .models import Contract

class ContractForm(forms.ModelForm):
    consent = forms.BooleanField(
        label="Согласен(а) с обработкой ПДн и условиями оферты", required=True
    )
    class Meta:
        model = Contract
        fields = ["client_name", "client_inn", "client_email", "client_phone"]
        labels = {
            "client_name": "Наименование/ФИО",
            "client_inn": "ИНН",
            "client_email": "Email",
            "client_phone": "Телефон",
        }
