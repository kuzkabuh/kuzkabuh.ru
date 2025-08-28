from django.shortcuts import render
from django.http import HttpRequest
from .forms import CalcForm
from .calculator import CalcInput, calculate
from .models import Tariff

def pricing_page(request: HttpRequest):
    request.breadcrumbs = [("Прайс", None)]
    form = CalcForm(initial={"regime": "usn", "orders_per_month": 100, "turnover": 500000, "employees": 0, "paperwork": 50})
    tariffs = Tariff.objects.all()
    return render(request, "pricing/pricing.html", {"form": form, "tariffs": tariffs})

def calc(request: HttpRequest):
    form = CalcForm(request.POST or None)
    result = None
    if form.is_valid():
        d = form.cleaned_data
        result = calculate(
            CalcInput(
                regime=d["regime"],
                orders_per_month=d["orders_per_month"],
                turnover=d["turnover"],
                employees=d["employees"],
                paperwork=d["paperwork"],
            )
        )
    return render(request, "pricing/_calc_result.html", {"form": form, "result": result})
