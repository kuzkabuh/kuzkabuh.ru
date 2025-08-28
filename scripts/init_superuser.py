#!/usr/bin/env python
import os
import sys
from pathlib import Path

# Добавляем корень проекта в sys.path, чтобы импортировался пакет apps.*
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

# Django settings
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "apps.core.settings")

# Подгружаем .env (чтобы работали DATABASE_URL и пр.)
try:
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
except Exception:
    pass

import django  # noqa
django.setup()

from django.contrib.auth import get_user_model  # noqa

User = get_user_model()

username = os.getenv("SUPERUSER_USERNAME", "admin")
email = os.getenv("SUPERUSER_EMAIL", "admin@kuzkabuh.ru")
password = os.getenv("SUPERUSER_PASSWORD", "ChangeMe123!")

u, created = User.objects.get_or_create(username=username, defaults={"email": email})
if created:
    u.set_password(password)
    u.is_superuser = True
    u.is_staff = True
    u.save()
    print(f"Создан суперпользователь: {username} / {email}")
else:
    print(f"Суперпользователь уже существует: {username}")