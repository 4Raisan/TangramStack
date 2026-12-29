import cancellation_deadline as api

from datetime import datetime, timedelta

start = datetime.fromisoformat('2026-12-29T12:00:00+05:30')
now = datetime.fromisoformat('2026-12-29T04:30:00+00:00')
notice = timedelta(hours=2)
assert api.cancellation(start, now, notice) == (now, True)
assert not api.cancellation(start, now + timedelta(seconds=1), notice)[1]
print('Passed')
