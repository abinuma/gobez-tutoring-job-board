from django.contrib import admin

from .models import Application
from .services import reopen_application, review_application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("vacancy", "tutor", "status", "created_at", "status_changed_at")
    list_filter = ("status",)
    search_fields = ("vacancy__title_en", "tutor__full_name", "tutor__user__email")
    readonly_fields = ("created_at", "updated_at", "status_changed_at")
    actions = ("shortlist", "hire", "reject", "reopen")

    @admin.action(description="Shortlist selected applications")
    def shortlist(self, request, queryset):
        for application in queryset:
            review_application(application=application, status="shortlisted")

    @admin.action(description="Hire selected applications")
    def hire(self, request, queryset):
        for application in queryset:
            review_application(application=application, status="hired")

    @admin.action(description="Reject selected applications")
    def reject(self, request, queryset):
        for application in queryset:
            review_application(application=application, status="rejected")

    @admin.action(description="Reopen selected applications")
    def reopen(self, request, queryset):
        for application in queryset:
            reopen_application(application=application)
