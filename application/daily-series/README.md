<h1><img src="assets/banner.svg" width="100%" alt="Daily Series Validator"></h1>

Reject gaps, duplicate dates, weekday mismatches and negative counts in a contribution calendar.

![Daily rows → Sequence → Weekday → Counts](assets/architecture.svg)

## Use in your project

Copy [daily_series.py](daily_series.py) into your project. Flatten your calendar into chronological records before validation. Supply weekday numbers from Sunday zero to Saturday six. The result is the number of valid days. Empty series raise an error.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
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
```

## Source

Adapted from [4Raisan · scripts/activity.py line 92](https://github.com/4Raisan/4Raisan/blob/dcf7b880785dbbc0a12bacf9ddedc26cfa9c1ab0/scripts/activity.py#L92) by Rashen Anupama (4Raisan). Inventory T201 · [MIT license](../../LICENSE).
