from django.conf import settings
from django.http import HttpResponseForbidden

class AdminSecureMiddleware:
    """
    Базовая защита админки:
    - админка доступна только по нестандартному URL (настройка ADMIN_URL)
    - опционально можно ограничить по заголовку/сети
    """

    def __init__(self, get_response):
        self.get_response = get_response
        self.admin_url = "/" + settings.ADMIN_URL

    def __call__(self, request):
        if request.path.startswith("/admin/"):
            # прямой доступ к /admin/ запрещаем
            return HttpResponseForbidden("Forbidden")
        return self.get_response(request)
