# apps/core/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from django.contrib.sitemaps.views import sitemap, index as sitemap_index

from apps.core.sitemaps import StaticViewSitemap, BlogPostSitemap

sitemaps = {
    "static": StaticViewSitemap(),
    "blog": BlogPostSitemap(),
}

urlpatterns = [
    # Админка (скрыта за нестандартным URL)
    path(settings.ADMIN_URL, admin.site.urls),

    # Публичные разделы
    path("", include("apps.pages.urls")),

    # Кастомные аккаунты выше стандартных auth-урлов
    path("accounts/", include(("apps.accounts.urls", "accounts"), namespace="accounts")),
    path("accounts/", include("django.contrib.auth.urls")),

    path("cabinet/", include("apps.cabinet.urls")),
    path("leads/", include("apps.leads.urls")),
    path("legal/", include("apps.legal.urls")),
    path("pricing/", include("apps.pricing.urls")),
    path("blog/", include("apps.blog.urls")),

    # robots.txt
    path(
        "robots.txt",
        TemplateView.as_view(template_name="robots.txt", content_type="text/plain"),
        name="robots",
    ),

    # Sitemaps: индекс и секции
    path("sitemap.xml", sitemap_index, {"sitemaps": sitemaps}, name="sitemap-index"),
    # ВАЖНО: имя ДОЛЖНО быть именно таким:
    path(
        "sitemap-<section>.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
]

# Интеграции подключаем только если модуль есть
try:
    __import__("apps.integrations.urls")
except Exception:
    pass
else:
    urlpatterns += [path("integrations/", include("apps.integrations.urls"))]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Хендлеры ошибок
handler400 = "apps.core.views.error_400"
handler403 = "apps.core.views.error_403"
handler404 = "apps.core.views.error_404"
handler500 = "apps.core.views.error_500"
