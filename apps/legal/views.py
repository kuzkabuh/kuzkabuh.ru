from io import BytesIO
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, FileResponse
from django.template.loader import render_to_string
from django.conf import settings
from weasyprint import HTML
from django.core.files.base import ContentFile
from .forms import ContractForm
from .models import Contract
from django.utils.timezone import now

def policy(request):
    request.breadcrumbs = [("Юридические", "/legal/"), ("Политика ПДн", None)]
    return render(request, "legal/policy.html")

def consent(request):
    request.breadcrumbs = [("Юридические", "/legal/"), ("Согласие ПДн", None)]
    return render(request, "legal/consent.html")

def offer(request):
    request.breadcrumbs = [("Юридические", "/legal/"), ("Публичная оферта", None)]
    return render(request, "legal/offer.html")

def contract_form(request):
    request.breadcrumbs = [("Юридические", "/legal/"), ("Типовой договор", None)]
    form = ContractForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        contract: Contract = form.save()
        # рендер PDF
        html = render_to_string(
            "legal/contract_pdf.html",
            {"contract": contract, "company": settings.COMPANY, "date": now(), "version": "1.0"},
        )
        pdf_io = BytesIO()
        HTML(string=html, base_url=str(settings.BASE_DIR)).write_pdf(pdf_io)
        pdf_content = pdf_io.getvalue()
        filename = f"contract_{contract.id}.pdf"
        contract.pdf.save(filename, ContentFile(pdf_content))
        return redirect("legal:contract_download", pk=contract.pk)
    return render(request, "legal/contract_form.html", {"form": form})

def contract_download(request, pk: int):
    contract = get_object_or_404(Contract, pk=pk)
    if contract.pdf and contract.pdf.name:
        return FileResponse(open(contract.pdf.path, "rb"), as_attachment=True, filename=contract.pdf.name.split("/")[-1])
    return HttpResponse("Файл не найден", status=404)
