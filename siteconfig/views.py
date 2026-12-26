from django.shortcuts import render

from .models import SiteSettings, Highlight
from people.models import Leader
from news.models import Notice, Event, GalleryAlbum


def home(request):
    context = {
        "dean": Leader.objects.filter(role="dean").first(),
        "notices": Notice.objects.filter(is_active=True)[:3],
        "events": Event.objects.filter(is_published=True).order_by("date")[:3],
        "highlights": Highlight.objects.all()[:3],
    }
    return render(request, "siteconfig/home.html", context)


def about(request):
    settings_obj = SiteSettings.load()
    lab_albums = GalleryAlbum.objects.filter(category="lab").prefetch_related("items")
    context = {
        "lab_albums": lab_albums,
        "has_research_content": bool(settings_obj.research_achievements_text.strip()),
    }
    return render(request, "siteconfig/about.html", context)
