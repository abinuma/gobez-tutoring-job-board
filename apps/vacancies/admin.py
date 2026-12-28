from django.contrib import admin
from django.utils import timezone

from .models import Vacancy


@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = ("title_en", "status", "pay_amount", "pay_type", "mode", "published_at")
    list_filter = ("status", "mode", "pay_type", "curriculum")
    search_fields = ("title_en", "title_am", "description_en")
    filter_horizontal = ("subjects",)
    actions = ("publish_vacancies", "close_vacancies")

    @admin.action(description="Publish selected vacancies")
    def publish_vacancies(self, request, queryset):
        queryset.update(status="open", published_at=timezone.now())

    @admin.action(description="Close selected vacancies")
    def close_vacancies(self, request, queryset):
        queryset.update(status="closed")
