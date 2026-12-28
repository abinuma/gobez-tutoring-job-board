from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Application


@login_required
def my_applications(request):
    applications = (
        Application.objects.filter(tutor__user=request.user)
        .select_related("vacancy", "vacancy__area")
        .order_by("-created_at")
    )
    return render(request, "applications/my_list.html", {"applications": applications})
