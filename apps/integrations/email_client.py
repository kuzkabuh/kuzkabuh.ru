from django.conf import settings
from django.core.mail import EmailMessage

def send_lead_email(subject: str, body: str, to=None):
    recipients = to or settings.EMAIL_TO
    email = EmailMessage(
        subject=subject,
        body=body,
        from_email=settings.EMAIL_FROM,
        to=recipients,
    )
    email.content_subtype = "html"
    email.send(fail_silently=True)
