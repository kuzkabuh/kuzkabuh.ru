from django.contrib import admin
from .models import Contract

@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ("created_at", "client_name", "client_email", "version", "pdf")
    readonly_fields = ("created_at", "pdf")
    search_fields = ("client_name", "client_email", "client_inn")
