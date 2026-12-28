from django.conf import settings
from django.core.mail import send_mail

try:
    from celery import shared_task
except ImportError:  # pragma: no cover - local test fallback before dependencies are installed

    def shared_task(function):
        function.delay = function
        return function


from .matching import matching_vacancies
from .models import AlertPreference, NotificationLog


@shared_task
def send_job_alerts_for_tutor(tutor_id):
    preference = AlertPreference.objects.select_related("tutor__user").get(tutor_id=tutor_id)
    if not preference.email_on:
        return 0
    sent = 0
    for vacancy in matching_vacancies(preference.tutor):
        log, created = NotificationLog.objects.get_or_create(
            tutor=preference.tutor,
            vacancy=vacancy,
            channel="email",
            defaults={"status": "sent"},
        )
        if not created:
            continue
        try:
            send_mail(
                subject=f"Gobez vacancy: {vacancy.title_en}",
                message=f"A tutoring vacancy matches your profile: {vacancy.title_en}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[preference.tutor.user.email],
            )
            sent += 1
        except Exception as exc:  # pragma: no cover - provider-specific failures
            log.status = "failed"
            log.error = str(exc)
            log.save(update_fields=["status", "error"])
    return sent


@shared_task
def send_application_status_email(application_id):
    from apps.applications.models import Application

    application = Application.objects.select_related("tutor__user", "vacancy").get(
        pk=application_id
    )
    send_mail(
        subject=f"Gobez application update: {application.get_status_display()}",
        message=(
            f"Your application for {application.vacancy.title_en} is now "
            f"{application.get_status_display().lower()}."
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[application.tutor.user.email],
    )
    return application.status
