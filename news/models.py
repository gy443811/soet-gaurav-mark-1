from django.db import models
from django.utils import timezone


class Notice(models.Model):
    title = models.CharField(max_length=200)
    issued_by = models.CharField(max_length=120, help_text="e.g. Examination Cell, Academic Office")
    date = models.DateField(default=timezone.now, help_text="Date to display on the notice.")
    pdf = models.FileField(upload_to="news/notices/", blank=True, null=True)
    image = models.ImageField(upload_to="news/notices/", blank=True, null=True,
                               help_text="Optional, if the notice is better shown as an image.")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-date", "-id"]

    def __str__(self):
        return self.title


class Event(models.Model):
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=120, blank=True, default="",
                                 help_text="e.g. Annual Technical Symposium, Industry Expert Talk")
    date = models.DateField()
    time_label = models.CharField(max_length=60, blank=True, default="",
                                   help_text="e.g. 09:30 AM Onwards")
    location = models.CharField(max_length=150, blank=True, default="")
    image = models.ImageField(upload_to="news/events/", blank=True, null=True)
    description = models.TextField(blank=True, default="")
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["date", "id"]

    def __str__(self):
        return self.title

    @property
    def is_upcoming(self):
        return self.date >= timezone.now().date()


class GalleryAlbum(models.Model):
    CATEGORY_CHOICES = [
        ("event", "Event"),
        ("lab", "Lab / Infrastructure"),
        ("research", "Research"),
        ("project", "Student Project"),
    ]

    title = models.CharField(max_length=150)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="event")
    description = models.CharField(max_length=250, blank=True, default="")
    cover_image = models.ImageField(upload_to="news/gallery/covers/", blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-date"]

    def __str__(self):
        return self.title


class GalleryItem(models.Model):
    album = models.ForeignKey(GalleryAlbum, related_name="items", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="news/gallery/items/", blank=True, null=True)
    video = models.FileField(upload_to="news/gallery/items/", blank=True, null=True,
                              help_text="Optional video upload instead of an image.")
    caption = models.CharField(max_length=200, blank=True, default="")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.caption or f"Item #{self.pk}"
