from django.shortcuts import render
from django.utils import timezone

from .models import Notice, Event, GalleryAlbum


def news_list(request):
    notices = Notice.objects.filter(is_active=True)
    events = Event.objects.filter(is_published=True, date__gte=timezone.now().date()).order_by("date")
    albums = GalleryAlbum.objects.filter(category="event").prefetch_related("items")
    context = {
        "notices": notices,
        "events": events,
        "albums": albums,
    }
    return render(request, "news/news.html", context)
