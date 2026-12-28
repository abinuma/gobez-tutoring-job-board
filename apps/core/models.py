from django.db import models


class TimestampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Subject(TimestampedModel):
    name_en = models.CharField(max_length=100, unique=True)
    name_am = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name_en"]

    def __str__(self):
        return self.name_en


class Area(TimestampedModel):
    name_en = models.CharField(max_length=100, unique=True)
    name_am = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=100, default="Addis Ababa")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["city", "name_en"]

    def __str__(self):
        return f"{self.name_en}, {self.city}"


class GradeLevel(TimestampedModel):
    name_en = models.CharField(max_length=100, unique=True)
    name_am = models.CharField(max_length=100, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name_en"]

    def __str__(self):
        return self.name_en
