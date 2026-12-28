from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .filters import VacancyFilterForm
from .models import Vacancy


def vacancy_list(request):
    form = VacancyFilterForm(request.GET or None)
    vacancies = (
        Vacancy.objects.public().select_related("area", "grade_level").prefetch_related("subjects")
    )
    if form.is_valid():
        if form.cleaned_data["q"]:
            vacancies = vacancies.filter(title_en__icontains=form.cleaned_data["q"])
        if form.cleaned_data["area"]:
            vacancies = vacancies.filter(area=form.cleaned_data["area"])
        if form.cleaned_data["subject"]:
            vacancies = vacancies.filter(subjects=form.cleaned_data["subject"])
        if form.cleaned_data["mode"]:
            vacancies = vacancies.filter(mode=form.cleaned_data["mode"])
        if form.cleaned_data["curriculum"]:
            vacancies = vacancies.filter(curriculum=form.cleaned_data["curriculum"])
    page_obj = Paginator(vacancies.distinct(), 10).get_page(request.GET.get("page"))
    context = {"form": form, "page_obj": page_obj}
    template = (
        "vacancies/_results.html"
        if request.headers.get("HX-Request") == "true"
        else "vacancies/list.html"
    )
    return render(request, template, context)


def vacancy_detail(request, pk):
    vacancy = get_object_or_404(
        Vacancy.objects.public().select_related("area", "grade_level").prefetch_related("subjects"),
        pk=pk,
    )
    return render(request, "vacancies/detail.html", {"vacancy": vacancy})
