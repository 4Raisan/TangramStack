import precision_notice as api

from datetime import datetime, timedelta, timezone

start = datetime(2026, 1, 1, tzinfo=timezone.utc)
end = start + timedelta(days=1)
assert 'daily' in api.notice(start, end, [start.date()])
assert 'one-minute' in api.notice(start, end, [end.date()])
print('Passed')
