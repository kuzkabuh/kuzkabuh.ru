from django import forms

class LeadForm(forms.Form):
    name = forms.CharField(label="Ваше имя", max_length=120)
    phone = forms.CharField(label="Телефон", max_length=50, required=False)
    email = forms.EmailField(label="Email", required=False)
    message = forms.CharField(label="Комментарий", widget=forms.Textarea, required=False)

    consent = forms.BooleanField(
        label="Согласен(а) с политикой обработки персональных данных", required=True
    )

    # простая защитная капча
    math_a = forms.IntegerField(widget=forms.HiddenInput())
    math_b = forms.IntegerField(widget=forms.HiddenInput())
    math_answer = forms.IntegerField(label="Сколько будет сумма?")

    hp = forms.CharField(required=False, widget=forms.HiddenInput())  # honeypot

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("hp"):
            raise forms.ValidationError("Спам запрещен")
        a = cleaned.get("math_a") or 0
        b = cleaned.get("math_b") or 0
        ans = cleaned.get("math_answer")
        if ans is None or ans != a + b:
            self.add_error("math_answer", "Неверный ответ")
        if not cleaned.get("email") and not cleaned.get("phone"):
            raise forms.ValidationError("Укажите телефон или email")
        return cleaned
