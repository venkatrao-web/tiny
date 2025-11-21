from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Link
import random
import string


def dashboard(request):
    return render(request, "links/dashboard.html")


def create_short_link(request):
    if request.method == "POST":
        original_url = request.POST.get("url")

        # Generate random shortcode
        code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))

        link = Link.objects.create(
            original_url=original_url,
            code=code,
            clicks=0
        )

        return render(request, "links/success.html", {"code": code})

    return render(request, "links/create.html")


def stats_page(request, code):
    try:
        link = Link.objects.get(code=code)
        return render(request, "links/stats.html", {"link": link})
    except Link.DoesNotExist:
        return render(request, "links/404.html", {"code": code})


def redirect_to_url(request, code):
    try:
        link = Link.objects.get(code=code)
        link.clicks += 1
        link.save()
        return redirect(link.original_url)
    except Link.DoesNotExist:
        return render(request, "links/404.html", {"code": code})
