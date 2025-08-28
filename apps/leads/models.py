from django.db import models

class Lead(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    name = models.CharField("Имя", max_length=120)
    phone = models.CharField("Телефон", max_length=50, blank=True)
    email = models.EmailField("Email", blank=True)
    message = models.TextField("Сообщение", blank=True)

    source_page = models.CharField("Страница", max_length=255, blank=True)
    utm = models.CharField("UTM", max_length=255, blank=True)

    consent = models.BooleanField("Согласие с ПДн", default=False)
    consent_at = models.DateTimeField("Дата согласия", null=True, blank=True)
    consent_ip = models.GenericIPAddressField("IP", null=True, blank=True)
    consent_ua = models.TextField("User-Agent", blank=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Лид"
        verbose_name_plural = "Лиды"

    def __str__(self):
        return f"{self.name} ({self.email or self.phone})"
