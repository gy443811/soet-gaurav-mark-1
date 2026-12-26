from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from siteconfig import views as siteconfig_views
from people import views as people_views
from academics import views as academics_views
from news import views as news_views
from committees import views as committees_views

admin.site.site_header = "Sanskaram University — SOET Admin"
admin.site.site_title = "SOET Admin"
admin.site.index_title = "Manage your website content"

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', siteconfig_views.home, name='home'),
    path('about/', siteconfig_views.about, name='about'),

    path('academics/', academics_views.course_list, name='academics'),
    path('academics/<slug:slug>/', academics_views.course_detail, name='course_detail'),
    path('academics/<slug:slug>/<slug:subject_slug>/', academics_views.subject_detail, name='subject_detail'),

    path('people/', people_views.people_list, name='people'),

    path('news/', news_views.news_list, name='news'),

    path('committees/', committees_views.committees_list, name='committees'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
