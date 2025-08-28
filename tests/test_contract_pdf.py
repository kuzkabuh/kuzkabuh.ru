from django.test import TestCase
from django.urls import reverse
from apps.legal.models import Contract

class ContractPDFSmokeTest(TestCase):
    def test_contract_pdf_generation(self):
        # Заполним форму
        resp = self.client.post(reverse("legal:contract_form"), {
            "client_name": "ООО Ромашка",
            "client_inn": "7700000000",
            "client_email": "test@example.com",
            "client_phone": "+7 900 000 00 00",
            "consent": "on"
        })
        # редирект на скачивание
        self.assertEqual(resp.status_code, 302)
        contract = Contract.objects.first()
        self.assertTrue(contract.pdf.name.endswith(".pdf"))
