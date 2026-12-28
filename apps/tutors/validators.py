from pathlib import Path

from django.core.exceptions import ValidationError

MAX_UPLOAD_SIZE = 5 * 1024 * 1024


def validate_upload(file, *, extensions, content_types, max_size=MAX_UPLOAD_SIZE):
    if file.size > max_size:
        raise ValidationError("The file must be 5 MB or smaller.")
    if Path(file.name).suffix.lower().lstrip(".") not in extensions:
        allowed = ", ".join(sorted(extensions)).upper()
        raise ValidationError(f"Use one of these file types: {allowed}.")
    if getattr(file, "content_type", None) not in content_types:
        raise ValidationError("The uploaded file type is not supported.")


def validate_profile_photo(file):
    validate_upload(
        file,
        extensions={"jpg", "jpeg", "png"},
        content_types={"image/jpeg", "image/png"},
    )


def validate_cv(file):
    validate_upload(
        file,
        extensions={"jpg", "jpeg", "png", "pdf"},
        content_types={"image/jpeg", "image/png", "application/pdf"},
    )
