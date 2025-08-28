from django.conf import settings
from django.utils.timezone import now
from .seo import localbusiness_ld_json

def company_context(request):
    return {
        "company": {
            "name": settings.COMPANY["name"],
            "ogrnip": settings.COMPANY["ogrnip"],
            "inn": settings.COMPANY["inn"],
            "bank": settings.COMPANY["bank"],
            "rs": settings.COMPANY["rs"],
            "bik": settings.COMPANY["bik"],
            "ks": settings.COMPANY["ks"],
            "phone": settings.COMPANY["phone"],
            "email": settings.COMPANY["email"],
            "telegram": settings.COMPANY["telegram"],
            "domain": settings.COMPANY["domain"],
            "address": settings.COMPANY["address"],
        },
        "localbusiness_json": localbusiness_ld_json(settings.COMPANY),
        "now": now(),
    }

def analytics_context(request):
    return {
        "metrica_id": settings.METRICA_ID,
        "ga4_id": settings.GA4_ID,
        "breadcrumbs": getattr(request, "breadcrumbs", None),
    }
