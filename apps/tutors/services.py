from django.db import transaction
from django.utils import timezone

REQUIRED_PROFILE_FIELDS = (
    "full_name",
    "birth_date",
    "phone",
    "sex",
    "religion",
    "area",
    "education_level",
    "field_of_study",
    "institution",
    "curricula",
)


def profile_completion_percentage(profile):
    completed = sum(bool(getattr(profile, field, None)) for field in REQUIRED_PROFILE_FIELDS)
    completed += bool(profile.subjects.exists())
    completed += bool(profile.grade_levels.exists())
    return round(completed / (len(REQUIRED_PROFILE_FIELDS) + 2) * 100)


def profile_is_complete(profile):
    return profile_completion_percentage(profile) == 100


@transaction.atomic
def submit_id_verification(tutor, *, id_number, front_image, back_image):
    from .models import IDVerification

    verification = IDVerification(
        tutor=tutor,
        front_image=front_image,
        back_image=back_image,
        status="pending",
    )
    verification.set_id_number(id_number)
    verification.save()
    return verification


@transaction.atomic
def review_id_verification(verification, *, reviewer, status, rejection_reason=""):
    if status not in {"approved", "rejected"}:
        raise ValueError("Review status must be approved or rejected.")
    verification.status = status
    verification.rejection_reason = rejection_reason if status == "rejected" else ""
    verification.reviewed_by = reviewer
    verification.reviewed_at = timezone.now()
    verification.save(
        update_fields=["status", "rejection_reason", "reviewed_by", "reviewed_at", "updated_at"]
    )
    return verification
