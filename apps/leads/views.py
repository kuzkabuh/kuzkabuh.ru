from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from django.utils.timezone import now
from .forms import LeadForm
from .models import Lead
from apps.integrations.email_client import send_lead_email
from apps.integrations.telegram_client import send_telegram_message

def create_lead(request: HttpRequest) -> HttpResponse:
    form = LeadForm(request.POST or None)
    if form.is_valid():
        data = form.cleaned_data
        lead = Lead.objects.create(
            name=data["name"],
            phone=data.get("phone", ""),
            email=data.get("email", ""),
            message=data.get("message", ""),
            source_page=request.META.get("HTTP_REFERER", ""),
            utm=request.GET.urlencode(),
            consent=True,
            consent_at=now(),
            consent_ip=request.META.get("REMOTE_ADDR"),
            consent_ua=request.META.get("HTTP_USER_AGENT", ""),
        )
        subject = "Новый лид KUZ’KA.BUH"
        body = f"""
        <h3>Новый лид</h3>
        <ul>
          <li><b>Имя:</b> {lead.name}</li>
          <li><b>Телефон:</b> {lead.phone}</li>
          <li><b>Email:</b> {lead.email}</li>
          <li><b>Сообщение:</b> {lead.message}</li>
          <li><b>Страница:</b> {lead.source_page}</li>
          <li><b>Согласие ПДн:</b> {lead.consent}</li>
        </ul>
        """
        send_lead_email(subject, body)
        tg = (
            f"<b>Новый лид</b>\n"
            f"Имя: {lead.name}\nТел: {lead.phone}\nEmail: {lead.email}\n"
            f"Сообщение: {lead.message}"
        )
        send_telegram_message(tg)

        if request.htmx:
            return render(request, "leads/lead_success.html", {"lead": lead})
        # обычный POST
        return render(request, "leads/lead_success.html", {"lead": lead})

    # ошибки валидации
    return render(request, "leads/_lead_form.html", {"form": form})
