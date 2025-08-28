from django.db import models

class Contract(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    client_name = models.CharField("Наименование/ФИО клиента", max_length=255)
    client_inn = models.CharField("ИНН", max_length=32, blank=True)
    client_email = models.EmailField("Email")
    client_phone = models.CharField("Телефон", max_length=50, blank=True)
    pdf = models.FileField(upload_to="contracts/", blank=True)

    version = models.CharField(max_length=16, default="1.0")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Договор"
        verbose_name_plural = "Договоры"

    def __str__(self):
        return f"Договор {self.id} ({self.client_name})"
