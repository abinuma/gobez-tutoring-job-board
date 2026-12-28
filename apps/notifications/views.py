from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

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
