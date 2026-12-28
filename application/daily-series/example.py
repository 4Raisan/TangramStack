import daily_series as api

day = dict(date='2026-12-27', weekday=0, count=4)
assert api.validate([day, dict(date='2026-12-28', weekday=1, count=0)]) == 2
for rows in ([], [day, day], [dict(day, count=-1)], [dict(day, weekday=6)]):
    try:
        api.validate(rows)
    except ValueError:
        continue
    raise AssertionError(rows)
print('Passed')
