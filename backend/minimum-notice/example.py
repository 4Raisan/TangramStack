import minimum_notice as api

from datetime import datetime
now = datetime.fromisoformat('2026-05-01T08:00:00+05:30')
start = datetime.fromisoformat('2026-05-01T04:30:00+00:00')
assert api.allowed(start, 2, now)
assert not api.allowed(start, 3, now)
print('Passed')
