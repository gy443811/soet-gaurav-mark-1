from django.contrib import admin
from .models import Course, Subject, Material


class MaterialInline(admin.TabularInline):
    model = Material
    extra = 1


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "degree_type", "duration_semesters", "is_active", "order")
    list_editable = ("order", "is_active")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "code", "full_name")


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "course", "semester", "order")
    list_filter = ("course", "semester")
    search_fields = ("name", "code")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [MaterialInline]


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ("title", "subject", "material_type", "uploaded_at")
    list_filter = ("material_type", "subject__course")
    search_fields = ("title",)
