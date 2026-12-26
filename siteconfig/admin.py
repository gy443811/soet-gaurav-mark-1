from django.contrib import admin
from django.urls import reverse
from django.shortcuts import redirect

from .models import SiteSettings, Highlight


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Branding", {
            "fields": ("university_name", "school_name", "logo",
                       ("powered_by_text", "powered_by_name"), "powered_by_logo", "tagline"),
        }),
        ("Home Page — Hero Banner", {
            "fields": ("hero_image", "hero_title", "hero_subtitle"),
        }),
        ("About the Department", {
            "fields": ("about_short_text", "about_full_text", "about_image",
                       "vision_text", "mission_text"),
        }),
        ("Research & Achievements (About page)", {
            "fields": ("research_achievements_text",),
            "description": "Leave blank while this section is undecided — the site will show "
                           "a 'Coming soon' placeholder automatically.",
        }),
        ("Documents", {
            "fields": ("academic_calendar_pdf",),
        }),
        ("Contact Details (shown in every footer)", {
            "fields": ("address", ("phone_primary", "phone_secondary"), "email", "footer_note"),
        }),
    )

    def has_add_permission(self, request):
        # Singleton: never allow a second row.
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        # Skip the list page entirely — go straight to the single settings form.
        obj = SiteSettings.load()
        return redirect(reverse("admin:siteconfig_sitesettings_change", args=[obj.pk]))


@admin.register(Highlight)
class HighlightAdmin(admin.ModelAdmin):
    list_display = ("title", "order")
    list_editable = ("order",)
    ordering = ("order",)
