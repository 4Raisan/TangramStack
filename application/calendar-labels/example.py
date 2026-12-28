import calendar_labels as api

from datetime import date

weeks = [([date(2026, i, 1)], x) for i, x in [(1, 0), (2, 40), (3, 68)]]
positions = api.labels(weeks, 80, 30)
assert [x for x, label in positions] == [0, 50]
assert api.labels([], 80, 30) == []
print('Passed')
