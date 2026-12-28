from django.core.management.base import BaseCommand

from apps.core.models import Area, GradeLevel, Subject

SUBJECTS = [
    ("Mathematics", "ሂሳብ"),
    ("Physics", "ፊዚክስ"),
    ("Chemistry", "ኬሚስትሪ"),
    ("Biology", "ባዮሎጂ"),
    ("English", "እንግሊዝኛ"),
    ("Amharic", "አማርኛ"),
]
AREAS = [
    ("Bole", "ቦሌ"),
    ("Kazanchis", "ቃዛንቺስ"),
    ("CMC", "ሲኤምሲ"),
    ("Old Airport", "ኦልድ አየር ማረፊያ"),
]
GRADES = [
    ("Primary", "የመጀመሪያ ደረጃ"),
    ("Grade 8", "8ኛ ክፍል"),
    ("Grade 9", "9ኛ ክፍል"),
    ("Grade 10", "10ኛ ክፍል"),
    ("Grade 11", "11ኛ ክፍል"),
    ("Grade 12", "12ኛ ክፍል"),
]


class Command(BaseCommand):
    help = "Seed Gobez lookup data for local development."

    def handle(self, *args, **options):
        for name_en, name_am in SUBJECTS:
            Subject.objects.update_or_create(
                name_en=name_en,
                defaults={"name_am": name_am, "is_active": True},
            )
        for name_en, name_am in AREAS:
            Area.objects.update_or_create(
                name_en=name_en,
                defaults={"name_am": name_am, "city": "Addis Ababa", "is_active": True},
            )
        for order, (name_en, name_am) in enumerate(GRADES, start=1):
            GradeLevel.objects.update_or_create(
                name_en=name_en,
                defaults={"name_am": name_am, "order": order},
            )
        self.stdout.write(self.style.SUCCESS("Gobez lookup data seeded."))
