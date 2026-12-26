from django.shortcuts import render

from .models import Leader, FacultyMember


def people_list(request):
    faculty = FacultyMember.objects.filter(is_active=True)
    specializations = sorted({f.specialization for f in faculty if f.specialization})
    context = {
        "dean": Leader.objects.filter(role="dean").first(),
        "hod": Leader.objects.filter(role="hod").first(),
        "faculty": faculty,
        "specializations": specializations,
    }
    return render(request, "people/people.html", context)
