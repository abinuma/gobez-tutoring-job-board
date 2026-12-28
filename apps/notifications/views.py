import json

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.csrf import csrf_exempt

from .channels.telegram import TelegramWebhookError, validate_webhook_secret
from .forms import AlertPreferenceForm
from .models import AlertPreference


@login_required
def alert_settings(request):
    preference, _ = AlertPreference.objects.get_or_create(tutor=request.user.tutor_profile)
    if request.method == "POST":
        form = AlertPreferenceForm(request.POST, instance=preference)
        if form.is_valid():
            form.save()
            return redirect("notifications:settings")
    else:
        form = AlertPreferenceForm(instance=preference)
    return render(request, "notifications/settings.html", {"form": form})


@csrf_exempt
def telegram_webhook(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=405)
    try:
        validate_webhook_secret(request)
    except TelegramWebhookError:
        return JsonResponse({"error": "Unauthorized"}, status=403)
    try:
        json.loads(request.body or b"{}")
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)
    return JsonResponse({"ok": True})
