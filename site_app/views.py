from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import LeadForm
from .models import Project, Review, Service
from .notifications import notify_new_lead


def _handle_lead(request):
    form = LeadForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        lead = form.save()
        notify_new_lead(lead)
        messages.success(request, "Заявка отправлена. Инженер перезвонит в течение 15 минут.")
        return form, True
    return form, False


def home(request):
    form, sent = _handle_lead(request)
    if sent:
        return redirect("/#order")
    return render(request, "site_app/home.html", {
        "services": Service.objects.filter(is_active=True),
        "projects": Project.objects.filter(is_active=True)[:6],
        "reviews": Review.objects.filter(is_active=True)[:6],
        "form": form,
    })


def services(request):
    return render(request, "site_app/services.html", {"services": Service.objects.filter(is_active=True)})


def portfolio(request):
    return render(request, "site_app/portfolio.html", {"projects": Project.objects.filter(is_active=True)})


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk, is_active=True)
    return render(request, "site_app/project_detail.html", {"project": project})


def contacts(request):
    form, sent = _handle_lead(request)
    if sent:
        return redirect("contacts")
    return render(request, "site_app/contacts.html", {"form": form})
