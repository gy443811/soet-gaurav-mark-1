from django.contrib import admin
from .models import Notice, Event, GalleryAlbum, GalleryItem


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ("title", "issued_by", "date", "is_active")
    list_editable = ("is_active",)
    list_filter = ("issued_by", "is_active")
    date_hierarchy = "date"


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "date", "location", "is_published", "is_upcoming")
    list_editable = ("is_published",)
    list_filter = ("is_published",)
    date_hierarchy = "date"


class GalleryItemInline(admin.TabularInline):
    model = GalleryItem
    extra = 1


@admin.register(GalleryAlbum)
class GalleryAlbumAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "date", "order")
    list_editable = ("order",)
    list_filter = ("category",)
    inlines = [GalleryItemInline]
