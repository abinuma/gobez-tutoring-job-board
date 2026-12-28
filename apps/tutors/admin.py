from django.contrib import admin

from .models import TutorProfile


@admin.register(TutorProfile)
class TutorProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "user", "area", "education_level", "accepts_remote")
    list_filter = ("education_level", "accepts_remote", "area")
    search_fields = ("full_name", "user__email", "phone")
    filter_horizontal = ("subjects", "grade_levels")
