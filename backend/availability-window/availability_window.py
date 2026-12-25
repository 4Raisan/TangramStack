from datetime import timezone


def utc(value):
    if value.utcoffset() is None:
        raise ValueError('Expected timezone-aware datetime')
    return value.astimezone(timezone.utc)


def available(start, end, windows):
    first, last = utc(start), utc(end)
    return first < last and any(utc(a) <= first and last <= utc(b) for a, b in windows)
