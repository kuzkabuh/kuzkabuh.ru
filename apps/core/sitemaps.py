from django.contrib.sitemaps import Sitemap
from django.urls import reverse, NoReverseMatch

class StaticViewSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.7

    def items(self):
        # Указывайте только реально существующие name из urls.py
        return ["home", "contacts"]

    def location(self, item):
        try:
            return reverse(item)
        except NoReverseMatch:
            return "/"

# Блог делаем опциональным: отсутствие модели/таблицы не должно ломать сайт
try:
    from apps.blog.models import Post  # type: ignore
except Exception:
    Post = None  # noqa: N816

class BlogPostSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        # Если модели нет или таблица ещё не создана — просто ничего не отдаём
        if not Post:
            return []
        try:
            # Подберите фильтр публикации, если он есть в модели (пример ниже закомментирован)
            # return Post.objects.filter(status="published").only("slug", "updated", "modified", "published_at")
            return list(Post.objects.all())
        except Exception:
            # Любые ошибки БД (ProgrammingError/OperationalError при отсутствии таблицы)
            return []

    def location(self, obj):
        # Если модель реализует get_absolute_url — используем его
        if hasattr(obj, "get_absolute_url"):
            try:
                return obj.get_absolute_url()
            except Exception:
                pass
        # В противном случае попробуем именованный маршрут блога по slug
        try:
            slug = getattr(obj, "slug", None)
            if slug:
                return reverse("blog:detail", kwargs={"slug": slug})
        except Exception:
            pass
        # Фолбэк
        return "/"

    def lastmod(self, obj):
        # Возвращаем максимально «свежее» поле, если оно есть
        for field in (
            "updated_at", "modified", "modified_at", "updated",
            "published_at", "created_at", "created",
        ):
            value = getattr(obj, field, None)
            if value:
                return value
        return None
