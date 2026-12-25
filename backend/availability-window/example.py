import availability_window as api

from datetime import datetime, timezone

def hour(h):
    return datetime(2026, 1, 1, h, tzinfo=timezone.utc)

windows = [(hour(8), hour(10)), (hour(10), hour(12))]
assert api.available(hour(9), hour(10), windows)
assert not api.available(hour(9), hour(11), windows)
assert not api.available(hour(10), hour(10), windows)
print('Passed')
