from django.contrib import admin

from .models import Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("vacancy", "tutor", "status", "created_at", "status_changed_at")
    list_filter = ("status",)
    search_fields = ("vacancy__title_en", "tutor__full_name", "tutor__user__email")
    readonly_fields = ("created_at", "updated_at", "status_changed_at")
