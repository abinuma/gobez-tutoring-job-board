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
