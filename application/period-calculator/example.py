import period_calculator as api

from datetime import datetime, timedelta

now = datetime.fromisoformat('2026-01-15T10:30:00+05:30')
start, end = api.bounds('last_month', now)
assert start.isoformat() == '2025-12-01T00:00:00+05:30'
assert end == api.bounds('this_month', now)[0]
assert api.bounds('rolling', now, 7) == (now - timedelta(days=7), now)
print('Passed')
