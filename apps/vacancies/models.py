from django.db import models
from django.utils import timezone

from apps.core.models import Area, GradeLevel, Subject, TimestampedModel


class VacancyQuerySet(models.QuerySet):
    def public(self):
        return self.filter(status="open", published_at__lte=timezone.now())


class Vacancy(TimestampedModel):
    PAY_TYPE_CHOICES = [("hourly", "Hourly"), ("monthly", "Monthly")]
    SEX_CHOICES = [("any", "Any"), ("male", "Male"), ("female", "Female")]
    RELIGION_CHOICES = [
        ("", "Any"),
        ("orthodox", "Orthodox"),
        ("muslim", "Muslim"),
        ("protestant", "Protestant"),
        ("catholic", "Catholic"),
        ("other", "Other"),
    ]
    CURRICULUM_CHOICES = [("local", "Local"), ("international", "International")]
    MODE_CHOICES = [("in_person", "In person"), ("remote", "Remote")]
    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("open", "Open"),
        ("filled", "Filled"),
        ("closed", "Closed"),
    ]

    title_en = models.CharField(max_length=200)
    title_am = models.CharField(max_length=200, blank=True)
    description_en = models.TextField()
    description_am = models.TextField(blank=True)
    pay_type = models.CharField(max_length=20, choices=PAY_TYPE_CHOICES)
    pay_amount = models.DecimalField(max_digits=10, decimal_places=2)
    negotiable = models.BooleanField(default=False)
    required_sex = models.CharField(max_length=10, choices=SEX_CHOICES, default="any")
    required_religion = models.CharField(max_length=20, choices=RELIGION_CHOICES, blank=True)
    grade_level = models.ForeignKey(
        GradeLevel, on_delete=models.PROTECT, related_name="vacancies", null=True, blank=True
    )
    curriculum = models.CharField(max_length=20, choices=CURRICULUM_CHOICES)
    mode = models.CharField(max_length=20, choices=MODE_CHOICES)
    area = models.ForeignKey(
        Area, on_delete=models.PROTECT, related_name="vacancies", null=True, blank=True
    )
    start_date = models.DateField()
    subjects = models.ManyToManyField(Subject, related_name="vacancies")
    days_per_week = models.PositiveSmallIntegerField()
    hours_per_day = models.DecimalField(max_digits=4, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")
    published_at = models.DateTimeField(null=True, blank=True)
    private_note = models.TextField(blank=True)

    objects = VacancyQuerySet.as_manager()

    class Meta:
        ordering = ["-published_at", "-created_at"]
        indexes = [
            models.Index(fields=["status", "published_at"]),
            models.Index(fields=["grade_level"]),
            models.Index(fields=["curriculum"]),
            models.Index(fields=["area"]),
            models.Index(fields=["mode"]),
        ]

    def __str__(self):
        return self.title_en

    @property
    def pay_label(self):
        suffix = "/hr" if self.pay_type == "hourly" else "/mo"
        return f"{self.pay_amount:g} ETB{suffix}"
