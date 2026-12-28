from django.shortcuts import get_object_or_404, render

from .models import Vacancy


def vacancy_list(request):
    vacancies = (
        Vacancy.objects.public().select_related("area", "grade_level").prefetch_related("subjects")
    )
    return render(request, "vacancies/list.html", {"vacancies": vacancies})


def vacancy_detail(request, pk):
    vacancy = get_object_or_404(
        Vacancy.objects.public().select_related("area", "grade_level").prefetch_related("subjects"),
        pk=pk,
    )
    return render(request, "vacancies/detail.html", {"vacancy": vacancy})
