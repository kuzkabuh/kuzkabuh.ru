from django.contrib import admin
from .models import Lead

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("created_at", "name", "email", "phone", "consent")
    list_filter = ("consent", "created_at")
    search_fields = ("name", "email", "phone", "message")
    readonly_fields = ("created_at", "consent_at", "consent_ip", "consent_ua")
