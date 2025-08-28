from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required
def dashboard(request):
    request.breadcrumbs = [("Кабинет", None)]
    cards = [
        ("Сверка с МП", "Скоро здесь появится сверка отчетов с маркетплейсами."),
        ("Отчеты", "Годовые и квартальные отчеты будут доступны в один клик."),
        ("Чат с бухгалтером", "Онлайн-чат для оперативной связи."),
        ("Документы", "Хранилище актов и закрывающих документов."),
    ]
    return render(request, "cabinet/dashboard.html", {"cards": cards})
