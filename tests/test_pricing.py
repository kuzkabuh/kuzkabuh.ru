from apps.pricing.calculator import CalcInput, calculate

def test_calculator_basic_usn():
    inp = CalcInput("usn", orders_per_month=200, turnover=600000, employees=0, paperwork=50)
    res = calculate(inp)
    assert res.tariff_code in {"grow", "pro", "corp"}
    assert res.price_min > 0 and res.price_max >= res.price_min

def test_calculator_corp_threshold():
    inp = CalcInput("osno", orders_per_month=4000, turnover=8000000, employees=10, paperwork=300)
    res = calculate(inp)
    assert res.tariff_code == "corp"
    assert res.price_max >= 80000
