import iso_date as api

assert api.parse('2024-02-29').day == 29
assert api.parse('2026-12-29T06:30:00Z').utcoffset().total_seconds() == 0
for bad in ('2025-02-29', '2026-12-29T11:00:00', '2026-12-29T11:00:00+05:90'):
    try:
        api.parse(bad)
    except ValueError:
        continue
    raise AssertionError(bad)
print('Passed')
