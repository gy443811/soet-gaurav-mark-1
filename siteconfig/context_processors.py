from .models import SiteSettings


def site_settings(request):
    from academics.models import Course
    from committees.models import Committee

    return {
        "site": SiteSettings.load(),
        "nav_courses": Course.objects.filter(is_active=True),
        "nav_committees": Committee.objects.filter(is_active=True),
    }
