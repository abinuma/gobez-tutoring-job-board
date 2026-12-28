from apps.vacancies.models import Vacancy


def vacancy_matches_profile(profile, vacancy):
    if vacancy.curriculum != profile.curricula:
        return False
    if (
        vacancy.grade_level_id
        and not profile.grade_levels.filter(pk=vacancy.grade_level_id).exists()
    ):
        return False
    if not profile.subjects.filter(pk__in=vacancy.subjects.values("pk")).exists():
        return False
    if vacancy.mode == "remote":
        return profile.accepts_remote
    return vacancy.area_id == profile.area_id


def matching_vacancies(profile):
    vacancies = (
        Vacancy.objects.public().select_related("area", "grade_level").prefetch_related("subjects")
    )
    return [vacancy for vacancy in vacancies if vacancy_matches_profile(profile, vacancy)]
