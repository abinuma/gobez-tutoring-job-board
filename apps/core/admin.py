from django.contrib import admin

from .models import Area, GradeLevel, Subject


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name_en", "name_am", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name_en", "name_am")


@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ("name_en", "city", "is_active")
    list_filter = ("city", "is_active")
    search_fields = ("name_en", "name_am", "city")


@admin.register(GradeLevel)
class GradeLevelAdmin(admin.ModelAdmin):
    list_display = ("name_en", "name_am", "order")
    ordering = ("order", "name_en")
    search_fields = ("name_en", "name_am")
