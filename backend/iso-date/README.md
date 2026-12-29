<h1><img src="assets/banner.svg" width="100%" alt="Strict ISO Date Validator"></h1>

Validate calendar dates and timestamps before accepting form data.

![Form value → Calendar → Time → Result](assets/architecture.svg)

## Use in your project

Copy [iso_date.py](iso_date.py) into your project. Accept a calendar date or a timestamp with seconds, optional milliseconds and an explicit zone. The return type is date or datetime. Reject missing fields before calling if your form requires a value.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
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
```

## Source

Adapted from [RaisanWall · src/lib/validation.ts line 91](https://github.com/4Raisan/RaisanWall/blob/d292d607f38148bc135f85bbfc92c941b4e9e57b/src/lib/validation.ts#L91) by Rashen Anupama (4Raisan). Inventory T254 · [MIT license](../../LICENSE).
