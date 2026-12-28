from allauth.account.models import EmailAddress
from django.db import transaction
from django.utils import timezone

from .models import Application

MAX_ACTIVE_APPLICATIONS = 5
ACTIVE_STATUSES = {"submitted", "shortlisted"}
REVIEW_TRANSITIONS = {
    "submitted": {"shortlisted", "rejected"},
    "shortlisted": {"hired", "rejected"},
}


class ApplicationRuleError(ValueError):
    pass


def _email_is_verified(user):
    return EmailAddress.objects.filter(user=user, verified=True).exists()


def _matches_vacancy(profile, vacancy):
    return (vacancy.required_sex in {"any", profile.sex}) and (
        not vacancy.required_religion or vacancy.required_religion == profile.religion
    )


@transaction.atomic
def apply_to_vacancy(*, user, vacancy, message=""):
    if not _email_is_verified(user):
        raise ApplicationRuleError("Verify your email before applying.")
    try:
        profile = user.tutor_profile
    except AttributeError as exc:
        raise ApplicationRuleError("Complete your tutor profile before applying.") from exc
    if not profile.is_complete:
        raise ApplicationRuleError("Complete your tutor profile before applying.")
    if (
        vacancy.status != "open"
        or not vacancy.published_at
        or vacancy.published_at > timezone.now()
    ):
        raise ApplicationRuleError("This vacancy is not open for applications.")
    if not _matches_vacancy(profile, vacancy):
        raise ApplicationRuleError("Your profile does not match this vacancy's requirements.")
    active_count = Application.objects.filter(tutor=profile, status__in=ACTIVE_STATUSES).count()
    if active_count >= MAX_ACTIVE_APPLICATIONS:
        raise ApplicationRuleError("You have reached the active application limit.")
    if Application.objects.filter(vacancy=vacancy, tutor=profile).exists():
        raise ApplicationRuleError("You have already applied to this vacancy.")
    return Application.objects.create(vacancy=vacancy, tutor=profile, message=message)


@transaction.atomic
def withdraw_application(*, application, user):
    if application.tutor.user_id != user.id:
        raise ApplicationRuleError("You cannot withdraw another tutor's application.")
    if application.status not in ACTIVE_STATUSES:
        raise ApplicationRuleError("Only active applications can be withdrawn.")
    application.status = "withdrawn"
    application.status_changed_at = timezone.now()
    application.save(update_fields=["status", "status_changed_at", "updated_at"])
    from apps.notifications.tasks import send_application_status_email

    send_application_status_email.delay(application.pk)
    return application


@transaction.atomic
def review_application(*, application, status):
    if status not in {"shortlisted", "hired", "rejected"}:
        raise ApplicationRuleError("Invalid review status.")
    if status not in REVIEW_TRANSITIONS.get(application.status, set()):
        raise ApplicationRuleError("This application cannot move to that status.")
    application.status = status
    application.status_changed_at = timezone.now()
    application.save(update_fields=["status", "status_changed_at", "updated_at"])
    if status == "hired":
        application.vacancy.status = "filled"
        application.vacancy.save(update_fields=["status", "updated_at"])
    from apps.notifications.tasks import send_application_status_email

    send_application_status_email.delay(application.pk)
    return application


@transaction.atomic
def reopen_application(*, application):
    if application.status not in {"rejected", "withdrawn"}:
        raise ApplicationRuleError("Only rejected or withdrawn applications can be reopened.")
    application.status = "submitted"
    application.status_changed_at = timezone.now()
    application.save(update_fields=["status", "status_changed_at", "updated_at"])
    if application.vacancy.status in {"closed", "filled"}:
        application.vacancy.status = "open"
        application.vacancy.published_at = timezone.now()
        application.vacancy.save(update_fields=["status", "published_at", "updated_at"])
    from apps.notifications.tasks import send_application_status_email

    send_application_status_email.delay(application.pk)
    return application
