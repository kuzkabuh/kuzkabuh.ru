import random
from django.shortcuts import render
from django.http import HttpRequest
from apps.leads.forms import LeadForm

def _set_breadcrumbs(request: HttpRequest, trail):
    request.breadcrumbs = trail

def home(request: HttpRequest):
    _set_breadcrumbs(request, [])
    # генерация капчи для формы
    a, b = random.randint(1, 5), random.randint(1, 5)
    form = LeadForm(initial={"math_a": a, "math_b": b})
    return render(request, "pages/home.html", {"lead_form": form})

def services(request: HttpRequest):
    _set_breadcrumbs(request, [("Услуги", None)])
    return render(request, "pages/services.html")

def contacts(request: HttpRequest):
    _set_breadcrumbs(request, [("Контакты", None)])
    a, b = random.randint(1, 9), random.randint(1, 9)
    form = LeadForm(initial={"math_a": a, "math_b": b})
    return render(request, "pages/contacts.html", {"lead_form": form})

def about(request: HttpRequest):
    _set_breadcrumbs(request, [("О нас", None)])
    return render(request, "pages/about.html")

def faq(request: HttpRequest):
    _set_breadcrumbs(request, [("FAQ", None)])
    # FAQ из фикстур будет выведен статикой на начальном этапе
    return render(request, "pages/about.html", {"faq_mode": True})
