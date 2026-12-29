from datetime import timedelta, timezone


def bounds(period, now, days=30):
    if now.utcoffset() is None:
        raise ValueError('A reporting timezone is required')
    if period == 'rolling':
        if type(days) is not int or days < 1:
            raise ValueError('Use a positive day count')
        start = now.astimezone(timezone.utc) - timedelta(days=days)
        return start.astimezone(now.tzinfo), now
    month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0, fold=0)
    if period == 'this_month':
        return month, now
    if period == 'last_month':
        return (month - timedelta(days=1)).replace(day=1), month
    raise ValueError('Unknown reporting period')
