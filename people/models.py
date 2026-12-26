from django.db import models


class Leader(models.Model):
    """Dean / Head of Department — shown on Home (message) and People (profile)."""

    ROLE_CHOICES = [
        ("dean", "Dean"),
        ("hod", "Head of Department"),
    ]

    role = models.CharField(max_length=10, choices=ROLE_CHOICES, unique=True)
    name = models.CharField(max_length=120)
    designation = models.CharField(max_length=150,
                                    help_text="e.g. Dean, School of Engineering & Technology")
    photo = models.ImageField(upload_to="people/leaders/", blank=True, null=True)
    message = models.TextField(
        blank=True, default="",
        help_text="Short quote shown in 'Message from the Dean / HOD' on the Home page.")
    bio = models.TextField(blank=True, default="", help_text="Full biography for the People page.")
    linkedin_url = models.URLField(blank=True, default="")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.name} ({self.get_role_display()})"


class FacultyMember(models.Model):
    name = models.CharField(max_length=120)
    designation = models.CharField(max_length=120, default="Assistant Professor")
    specialization = models.CharField(max_length=150, blank=True, default="",
                                       help_text="Used by the specialization filter on the People page.")
    photo = models.ImageField(upload_to="people/faculty/", blank=True, null=True)
    bio = models.TextField(blank=True, default="")
    linkedin_url = models.URLField(blank=True, default="")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name
