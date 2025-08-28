from django import forms

REGIME_CHOICES = [
    ("npd", "НПД / самозанятый"),
    ("usn", "УСН"),
    ("osno", "ОСНО"),
]

class CalcForm(forms.Form):
    regime = forms.ChoiceField(label="Режим налогообложения", choices=REGIME_CHOICES)
    orders_per_month = forms.IntegerField(label="Заказы в месяц", min_value=0)
    turnover = forms.IntegerField(label="Оборот в месяц, ₽", min_value=0)
    employees = forms.IntegerField(label="Сотрудников", min_value=0)
    paperwork = forms.IntegerField(label="Объем первички в мес.", min_value=0)
