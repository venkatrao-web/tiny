import json
from django.http import JsonResponse
from django.utils import timezone
from .models import Link

def create_link(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=405)

    data = json.loads(request.body)

    url = data.get("url")
    code = data.get("code")

    if not url:
        return JsonResponse({"error": "URL required"}, status=400)

    if Link.objects.filter(code=code).exists():
        return JsonResponse({"error": "Code exists"}, status=409)

    link = Link.objects.create(url=url, code=code)
    return JsonResponse({
        "code": link.code,
        "url": link.url,
        "clicks": link.clicks
    })

def list_links(request):
    links = Link.objects.all().order_by("-created_at")
    data = [
        {
            "code": l.code,
            "url": l.url,
            "clicks": l.clicks,
            "last_clicked": l.last_clicked
        }
        for l in links
    ]
    return JsonResponse(data, safe=False)

def link_stats(request, code):
    try:
        link = Link.objects.get(code=code)
    except Link.DoesNotExist:
        return JsonResponse({"error": "Not found"}, status=404)

    return JsonResponse({
        "code": link.code,
        "url": link.url,
        "clicks": link.clicks,
        "last_clicked": link.last_clicked
    })

def delete_link(request, code):
    if request.method != "DELETE":
        return JsonResponse({"error": "DELETE required"}, status=405)

    try:
        Link.objects.get(code=code).delete()
        return JsonResponse({"deleted": True})
    except Link.DoesNotExist:
        return JsonResponse({"error": "Not found"}, status=404)
