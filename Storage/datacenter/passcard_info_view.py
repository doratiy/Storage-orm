import datetime
from datacenter.models import Passcard
from datacenter.models import Visit
from django.shortcuts import render
from django.utils.timezone import localtime
from datetime import datetime
from django.shortcuts import get_object_or_404
from time_functions import is_visit_long
from time_functions import get_duration



def passcard_info_view(request, passcode):
    this_passcard_visits = []
    passcard = get_object_or_404(Passcard, passcode=passcode)
    passcard_visits = Visit.objects.filter(passcard=passcard)

    for visit in passcard_visits:
        duration = get_duration(visit)
        status = is_visit_long(duration)
        entered_at = datetime.fromisoformat(f"{localtime(visit.entered_at)}")

        dictionary = {
            'entered_at': entered_at,
            'duration': duration,
            'is_strange': status
        }

        this_passcard_visits.append(dictionary)

    context = {
        'passcard': passcard,
        'this_passcard_visits': this_passcard_visits
    }

    return render(request, 'passcard_info.html', context)
