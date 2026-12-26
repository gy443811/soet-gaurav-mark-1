from django.contrib import admin
from .models import Leader, FacultyMember


@admin.register(Leader)
class LeaderAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "designation", "order")
    list_filter = ("role",)
    fields = ("role", "name", "designation", "photo", "message", "bio", "linkedin_url", "order")


@admin.register(FacultyMember)
class FacultyMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "designation", "specialization", "is_active", "order")
    list_editable = ("order", "is_active")
    list_filter = ("specialization", "is_active")
    search_fields = ("name", "designation", "specialization")
