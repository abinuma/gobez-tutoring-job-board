from django.contrib import admin

from .models import IDVerification, TutorProfile


@admin.register(TutorProfile)
class TutorProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "user", "area", "education_level", "accepts_remote")
    list_filter = ("education_level", "accepts_remote", "area")
    search_fields = ("full_name", "user__email", "phone")
    filter_horizontal = ("subjects", "grade_levels")


@admin.register(IDVerification)
class IDVerificationAdmin(admin.ModelAdmin):
    list_display = ("tutor", "status", "reviewed_at", "reviewed_by")
    list_filter = ("status",)
    search_fields = ("tutor__full_name", "tutor__user__email")
    readonly_fields = ("id_number", "reviewed_at", "reviewed_by")
