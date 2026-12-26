from django.db import models
from django.utils.text import slugify


class Committee(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    purpose = models.TextField(
        blank=True, default="",
        help_text="Purpose & responsibilities. Leave blank to show 'Details to be updated soon'.")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "name"]
        verbose_name_plural = "Committees"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class CommitteeMember(models.Model):
    ROLE_CHOICES = [
        ("coordinator", "Coordinator"),
        ("member", "Member"),
    ]

    committee = models.ForeignKey(Committee, related_name="members", on_delete=models.CASCADE)
    name = models.CharField(max_length=120, default="To be updated")
    role = models.CharField(max_length=15, choices=ROLE_CHOICES, default="member")
    designation = models.CharField(max_length=150, blank=True, default="")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.name} — {self.committee.name}"
