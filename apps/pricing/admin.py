from django.contrib import admin
from .models import Tariff

@admin.register(Tariff)
class TariffAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "order", "min_price", "max_price", "sla_hours")
    list_display_links = ("code", "name")
    list_editable = ("order", "min_price", "max_price", "sla_hours")
    search_fields = ("code", "name")
