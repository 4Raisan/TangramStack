from datetime import datetime, timedelta, timezone


def allowed(start, hours, now=None):
    now = now or datetime.now(timezone.utc)
    if start.utcoffset() is None or now.utcoffset() is None or hours < 0:
        raise ValueError('Expected aware dates and nonnegative notice')
    elapsed = start.astimezone(timezone.utc) - now.astimezone(timezone.utc)
    return elapsed >= timedelta(hours=hours)
