from django.http import JsonResponse
from django.shortcuts import render


def home(request):
    context = {
        "project_name": "warrant_pro",
        "status": "ready",
    }
    return render(request, "core/home.html", context)


def healthcheck(request):
    return JsonResponse({"project": "warrant_pro", "status": "ok"})
