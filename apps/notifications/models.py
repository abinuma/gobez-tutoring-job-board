from django.db import models

from apps.tutors.models import TutorProfile
from apps.vacancies.models import Vacancy


class AlertPreference(models.Model):
    tutor = models.OneToOneField(
        TutorProfile, on_delete=models.CASCADE, related_name="alert_preference"
    )
    email_on = models.BooleanField(default=True)
    telegram_on = models.BooleanField(default=False)
    sms_on = models.BooleanField(default=False)
    telegram_chat_id = models.CharField(max_length=100, blank=True)
    telegram_link_token = models.CharField(max_length=100, blank=True)
    telegram_link_expires_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Alert preferences for {self.tutor}"


class NotificationLog(models.Model):
    STATUS_CHOICES = [("sent", "Sent"), ("failed", "Failed")]
    CHANNEL_CHOICES = [("email", "Email"), ("telegram", "Telegram"), ("sms", "SMS")]

    tutor = models.ForeignKey(
        TutorProfile, on_delete=models.CASCADE, related_name="notification_logs"
    )
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, related_name="notification_logs")
    channel = models.CharField(max_length=20, choices=CHANNEL_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    error = models.TextField(blank=True)
    sent_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["tutor", "vacancy", "channel"], name="unique_notification_channel"
            )
        ]

    def __str__(self):
        return f"{self.channel} alert for {self.tutor}"
