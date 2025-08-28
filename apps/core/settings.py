# apps/core/settings.py
import os
from pathlib import Path
from dotenv import load_dotenv
import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env")
ENV = os.getenv

# ---------------------------------------------------------------------
# Core
# ---------------------------------------------------------------------
SECRET_KEY = ENV("DJANGO_SECRET_KEY", "dev-secret")
DEBUG = ENV("DJANGO_DEBUG", "false").lower() == "true"

ALLOWED_HOSTS = [
    h.strip() for h in ENV("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").split(",") if h.strip()
]
CSRF_TRUSTED_ORIGINS = [
    f"https://{h}" for h in ALLOWED_HOSTS if h not in ("localhost", "127.0.0.1", "[::1]")
]

INSTALLED_APPS = [
    # Django
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sitemaps",
    "django.contrib.humanize",  # фильтры humanize

    # Third-party
    "crispy_forms",
    "django_filters",
    "crispy_bootstrap5",
    "django_htmx",
    "taggit",

    # Local apps
    "apps.core",
    "apps.pages",
    "apps.accounts",
    "apps.cabinet",
    "apps.leads",
    "apps.legal",
    "apps.pricing",
    "apps.blog",
    "apps.integrations",
]

CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.gzip.GZipMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "django_htmx.middleware.HtmxMiddleware",
    "apps.core.middleware.AdminSecureMiddleware",
]

ROOT_URLCONF = "apps.core.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                # Глобальные данные для шаблонов (company, breadcrumbs и т.д.)
                "apps.core.context_processors.context",
            ],
            # Делаем humanize доступным глобально (intcomma, intword и т.п.)
            "builtins": ["django.contrib.humanize.templatetags.humanize"],
        },
    },
]

WSGI_APPLICATION = "apps.core.wsgi.application"
ASGI_APPLICATION = "apps.core.asgi.application"

# ---------------------------------------------------------------------
# Database
# ---------------------------------------------------------------------
DATABASES = {
    "default": dj_database_url.config(
        env="DATABASE_URL",
        default="sqlite:///" + str(BASE_DIR / "db.sqlite3"),
        conn_max_age=600,
    )
}

# ---------------------------------------------------------------------
# Auth
# ---------------------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator", "OPTIONS": {"min_length": 8}},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# URL’ы для авторизации/редиректов
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "cabinet:dashboard"
LOGOUT_REDIRECT_URL = "home"
# Если используешь кастомную модель пользователя — раскомментируй:
# AUTH_USER_MODEL = "accounts.User"

# ---------------------------------------------------------------------
# Internationalization
# ---------------------------------------------------------------------
LANGUAGE_CODE = "ru-ru"
TIME_ZONE = "Europe/Moscow"
USE_I18N = True
USE_TZ = True

# ---------------------------------------------------------------------
# Static & Media
# ---------------------------------------------------------------------
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ---------------------------------------------------------------------
# Email
# ---------------------------------------------------------------------
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = ENV("EMAIL_HOST", "")
EMAIL_PORT = int(ENV("EMAIL_PORT", "587"))
EMAIL_HOST_USER = ENV("EMAIL_USER", "")
EMAIL_HOST_PASSWORD = ENV("EMAIL_PASSWORD", "")
EMAIL_USE_TLS = True
DEFAULT_FROM_EMAIL = ENV("EMAIL_FROM", "no-reply@kuzkabuh.ru")
EMAIL_TO = [e.strip() for e in ENV("EMAIL_TO", "leads@kuzkabuh.ru").split(",") if e.strip()]

# ---------------------------------------------------------------------
# Telegram
# ---------------------------------------------------------------------
TELEGRAM_BOT_TOKEN = ENV("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = ENV("TELEGRAM_CHAT_ID", "")

# ---------------------------------------------------------------------
# Company data (footer & JSON-LD)
# ---------------------------------------------------------------------
COMPANY = {
    "name": ENV("COMPANY_NAME", "ИП Кузнецов Артем Александрович"),
    "ogrnip": ENV("COMPANY_OGRNIP", "324508100698384"),
    "inn": ENV("COMPANY_INN", "503206586010"),
    "bank": ENV("COMPANY_BANK", "АО «ТБанк»"),
    "rs": ENV("COMPANY_RS", "40802810600007486130"),
    "bik": ENV("COMPANY_BIK", "044525974"),
    "ks": ENV("COMPANY_KS", "30101810145250000974"),
    "phone": ENV("COMPANY_PHONE", "+7 (977) 871-23-01"),
    "email": ENV("COMPANY_EMAIL", "i@artem-kuznetsov.ru"),
    "telegram": ENV("COMPANY_TELEGRAM", "@kuzkabuh_bot"),
    "domain": ENV("COMPANY_DOMAIN", "kuzkabuh.ru"),
    "address": ENV("COMPANY_ADDRESS", "Россия, г. Одинцово, Можайское шоссе ул., д. 29, кв. 25"),
}

# ---------------------------------------------------------------------
# Analytics
# ---------------------------------------------------------------------
METRICA_ID = ENV("METRICA_ID", "")
GA4_ID = ENV("GA4_ID", "")

# ---------------------------------------------------------------------
# Security (prod)
# ---------------------------------------------------------------------
if not DEBUG:
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_HSTS_SECONDS = 31536000
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True  # (!) исправлена опечатка
    SECURE_HSTS_PRELOAD = True
    # Если работает за прокси/NGINX, можно раскомментировать:
    # SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

# ---------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------
LOG_DIR = Path("/var/log/kuzkabuh") if not DEBUG else BASE_DIR
LOG_DIR.mkdir(parents=True, exist_ok=True)
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "rotating_file": {
            "class": "logging.handlers.RotatingFileHandler",
            "filename": str(LOG_DIR / "kuzkabuh.log"),
            "maxBytes": 1024 * 1024 * 5,
            "backupCount": 3,
            "formatter": "verbose",
            "encoding": "utf-8",
        },
        "console": {"class": "logging.StreamHandler", "formatter": "simple"},
    },
    "formatters": {
        "verbose": {"format": "[{asctime}] {levelname} {name}: {message}", "style": "{"},
        "simple": {"format": "{levelname} {message}", "style": "{"},
    },
    "root": {"handlers": ["rotating_file", "console"], "level": "INFO"},
}

# ---------------------------------------------------------------------
# Admin
# ---------------------------------------------------------------------
ADMIN_URL = ENV("ADMIN_URL", "admin-secure/")
