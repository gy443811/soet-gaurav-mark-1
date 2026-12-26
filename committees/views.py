from django.shortcuts import render

from .models import Committee


def committees_list(request):
    committees = Committee.objects.filter(is_active=True).prefetch_related("members")
    return render(request, "committees/committees.html", {"committees": committees})
