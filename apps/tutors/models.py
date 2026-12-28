from django.conf import settings
from django.db import models

from apps.core.models import Area, GradeLevel, Subject, TimestampedModel

from .crypto import decrypt_value, encrypt_value
from .storage import PrivateFileStorage
from .validators import validate_cv, validate_profile_photo


def private_upload_path(instance, filename):
    from uuid import uuid4

    extension = filename.rsplit(".", 1)[-1].lower() if "." in filename else "bin"
    return f"tutors/{instance.user_id}/{uuid4().hex}.{extension}"


private_storage = PrivateFileStorage()


class TutorProfile(TimestampedModel):
    SEX_CHOICES = [("male", "Male"), ("female", "Female")]
    RELIGION_CHOICES = [
        ("orthodox", "Orthodox"),
        ("muslim", "Muslim"),
        ("protestant", "Protestant"),
        ("catholic", "Catholic"),
        ("other", "Other"),
    ]
    EDUCATION_CHOICES = [
        ("student", "Student"),
        ("diploma", "Diploma"),
        ("degree", "Degree"),
        ("masters", "Masters"),
        ("phd", "PhD"),
    ]
    CURRICULUM_CHOICES = [("local", "Local"), ("international", "International")]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tutor_profile"
    )
    full_name = models.CharField(max_length=200)
    birth_date = models.DateField()
    phone = models.CharField(max_length=30)
    sex = models.CharField(max_length=10, choices=SEX_CHOICES)
    religion = models.CharField(max_length=20, choices=RELIGION_CHOICES)
    area = models.ForeignKey(Area, on_delete=models.PROTECT, related_name="tutor_profiles")
    education_level = models.CharField(max_length=20, choices=EDUCATION_CHOICES)
    field_of_study = models.CharField(max_length=150)
    institution = models.CharField(max_length=200)
    experience_years = models.PositiveIntegerField(default=0)
    experience_details = models.TextField(blank=True)
    subjects = models.ManyToManyField(Subject, related_name="tutor_profiles")
    grade_levels = models.ManyToManyField(GradeLevel, related_name="tutor_profiles")
    curricula = models.CharField(max_length=20, choices=CURRICULUM_CHOICES)
    accepts_remote = models.BooleanField(default=False)
    photo = models.ImageField(
        storage=private_storage,
        upload_to=private_upload_path,
        blank=True,
        validators=[validate_profile_photo],
    )
    cv = models.FileField(
        storage=private_storage,
        upload_to=private_upload_path,
        blank=True,
        validators=[validate_cv],
    )
    religion_consent_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["full_name"]

    def __str__(self):
        return self.full_name

    @property
    def completion_percentage(self):
        from .services import profile_completion_percentage

        return profile_completion_percentage(self)

    @property
    def is_complete(self):
        from .services import profile_is_complete

        return profile_is_complete(self)

    @property
    def is_verified(self):
        return self.id_verifications.filter(status="approved").exists()


class IDVerification(TimestampedModel):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    ]

    tutor = models.ForeignKey(
        TutorProfile, on_delete=models.CASCADE, related_name="id_verifications"
    )
    id_number = models.BinaryField()
    front_image = models.ImageField(
        storage=private_storage,
        upload_to=private_upload_path,
        validators=[validate_profile_photo],
    )
    back_image = models.ImageField(
        storage=private_storage,
        upload_to=private_upload_path,
        validators=[validate_profile_photo],
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    rejection_reason = models.TextField(blank=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="reviewed_id_verifications",
        null=True,
        blank=True,
    )

    def set_id_number(self, value):
        self.id_number = encrypt_value(value)

    @property
    def id_number_value(self):
        return decrypt_value(self.id_number)
