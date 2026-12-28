from datetime import datetime, timedelta, timezone


def notice(start, end, legacy_days, zone=timezone.utc):
    if start.utcoffset() is None or end.utcoffset() is None or start.timestamp() >= end.timestamp():
        raise ValueError('Expected an increasing range of aware timestamps')
    for day in legacy_days:
        lower = datetime.combine(day, datetime.min.time(), zone)
        upper = lower + timedelta(days=1)
        if lower.timestamp() < end.timestamp() and upper.timestamp() > start.timestamp():
            return 'Includes daily totals. Partial days may include activity outside this range.'
    return 'Activity is grouped into one-minute buckets.'
