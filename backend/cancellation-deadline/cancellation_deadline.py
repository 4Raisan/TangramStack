from datetime import timezone, timedelta


def cancellation(start, now, notice):
    if start.utcoffset() is None or now.utcoffset() is None:
        raise ValueError('Provide timezone-aware instants')
    if notice < timedelta():
        raise ValueError('Negative notice period')
    deadline = start.astimezone(timezone.utc) - notice
    return deadline, now.astimezone(timezone.utc) <= deadline
