from dataclasses import dataclass

@dataclass
class CalcInput:
    regime: str  # usn, osno, npd
    orders_per_month: int
    turnover: int
    employees: int
    paperwork: int  # объем первички (документов) в мес.

@dataclass
class CalcResult:
    tariff_code: str
    tariff_name: str
    price_min: int
    price_max: int
    notes: str

def calculate(inp: CalcInput) -> CalcResult:
    # Правила (примерная логика):
    base_map = {
        "npd": ("start", "Старт", 7000, 12000),
        "usn": ("grow", "Рост", 12000, 22000),
        "osno": ("pro", "Профи", 22000, 45000),
    }
    code, name, pmin, pmax = base_map.get(inp.regime, ("grow", "Рост", 12000, 22000))

    # Нагрузка по заказам/обороту/сотрудникам/первичке
    factor = 1.0
    if inp.orders_per_month > 1000 or inp.turnover > 3000000:
        factor += 0.5
    elif inp.orders_per_month > 300 or inp.turnover > 1000000:
        factor += 0.25

    if inp.employees >= 5:
        factor += 0.2
    elif inp.employees >= 1:
        factor += 0.1

    if inp.paperwork > 200:
        factor += 0.3
    elif inp.paperwork > 80:
        factor += 0.15

    price_min = int(pmin * factor)
    price_max = int(pmax * factor)

    # Корп кейс
    if price_max >= 60000 or inp.turnover > 7000000 or inp.orders_per_month > 3000:
        return CalcResult("corp", "Корп", max(50000, price_min), max(80000, price_max), "Индивидуальные условия")

    return CalcResult(code, name, price_min, price_max, "Рекомендованный пакет")
