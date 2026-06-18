from datetime import datetime, timedelta, timezone
from django.utils.timezone import localtime


def get_duration(visit):
    entered_at = datetime.fromisoformat(f"{localtime(visit.entered_at)}")
    leaved_at = datetime.fromisoformat(f"{localtime(visit.leaved_at)}")
    time_now = datetime.now(timezone(timedelta(hours=3)))

    if visit.leaved_at is not None:
        duration = leaved_at - entered_at
    else:
        duration = time_now - entered_at
    return duration



def is_visit_long(duration):
    limit = timedelta(hours=1)
    if duration > limit:
        return True
    return False