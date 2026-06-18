from datacenter.models import Visit
from django.shortcuts import render
from django.utils.timezone import localtime
from datetime import datetime
from time_functions import get_duration, is_visit_long


def storage_information_view(request):
    non_closed_visits = []
    visits = Visit.objects.all()

    for visit in visits:
        if visit.leaved_at is None:
            duration = get_duration(visit)
            entered_at = datetime.fromisoformat(f"{localtime(visit.entered_at)}")
            entered_at = entered_at.strftime("%d.%m.%Y %H:%M")
            status = is_visit_long(duration)

            dictionary = {
                'who_entered': visit.passcard.owner_name,
                'entered_at': entered_at,
                'duration': str(duration).split(".")[0],
                'is_strange': status
            }
            non_closed_visits.append(dictionary)
        else:
            continue

    context = {
        'non_closed_visits': non_closed_visits,
    }

    return render(request, 'storage_information.html', context)
