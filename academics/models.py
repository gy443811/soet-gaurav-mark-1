from django.db import models
from django.utils.text import slugify


class Course(models.Model):
    DEGREE_CHOICES = [
        ("Undergraduate", "Undergraduate"),
        ("Postgraduate", "Postgraduate"),
        ("Diploma", "Diploma"),
    ]

    name = models.CharField(max_length=120, help_text="e.g. B.Tech CSE")
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    full_name = models.CharField(max_length=200, help_text="e.g. Bachelor of Technology in Computer Science & Engineering")
    code = models.CharField(max_length=10, blank=True, default="",
                             help_text="Branch code used on notice boards, e.g. 301")
    degree_type = models.CharField(max_length=20, choices=DEGREE_CHOICES, default="Undergraduate")
    duration_semesters = models.PositiveSmallIntegerField(default=8)
    description = models.TextField(blank=True, default="")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Subject(models.Model):
    course = models.ForeignKey(Course, related_name="subjects", on_delete=models.CASCADE)
    code = models.CharField(max_length=20, blank=True, default="")
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, blank=True)
    semester = models.PositiveSmallIntegerField(default=1)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["semester", "order", "name"]
        unique_together = ("course", "slug")

    def __str__(self):
        return f"{self.name} ({self.course.name}, Sem {self.semester})"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Material(models.Model):
    TYPE_CHOICES = [
        ("notes", "Notes"),
        ("syllabus", "Syllabus"),
        ("pyq", "Previous Year Question Papers"),
    ]

    subject = models.ForeignKey(Subject, related_name="materials", on_delete=models.CASCADE)
    material_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    title = models.CharField(max_length=150)
    file = models.FileField(upload_to="academics/materials/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["material_type", "-uploaded_at"]

    def __str__(self):
        return f"{self.title} ({self.get_material_type_display()})"
