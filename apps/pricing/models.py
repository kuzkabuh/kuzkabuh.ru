from django.db import models

class Tariff(models.Model):
    code = models.SlugField(unique=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    min_price = models.PositiveIntegerField()
    max_price = models.PositiveIntegerField()
    sla_hours = models.PositiveIntegerField(default=24)
    limits = models.TextField(blank=True)
    includes = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name = "Тариф"
        verbose_name_plural = "Тарифы"

    def __str__(self):
        return self.name
