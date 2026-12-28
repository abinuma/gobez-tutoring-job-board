from django.db import models

from apps.tutors.models import TutorProfile
from apps.vacancies.models import Vacancy


class Application(models.Model):
    STATUS_CHOICES = [
        ("submitted", "Submitted"),
        ("shortlisted", "Shortlisted"),
        ("hired", "Hired"),
        ("rejected", "Rejected"),
        ("withdrawn", "Withdrawn"),
    ]

    vacancy = models.ForeignKey(Vacancy, on_delete=models.PROTECT, related_name="applications")
    tutor = models.ForeignKey(TutorProfile, on_delete=models.PROTECT, related_name="applications")
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="submitted")
    status_changed_at = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["vacancy", "tutor"], name="unique_vacancy_tutor")
        ]
        indexes = [models.Index(fields=["status"])]
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.tutor} → {self.vacancy}"
