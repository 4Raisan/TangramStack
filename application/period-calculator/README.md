<h1><img src="assets/banner.svg" width="100%" alt="Calendar and Rolling Periods"></h1>

Convert calendar and rolling period choices into concrete time ranges.

![Report → Local clock → UTC → Query](assets/architecture.svg)

## Use in your project

Copy [period_calculator.py](period_calculator.py) into your project. Pass an aware datetime in the reporting timezone. The range includes its start and excludes its end. Rolling days use exact 24-hour intervals. Calendar months use local midnight boundaries. Convert endpoints to UTC before querying UTC records.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import period_calculator as api

from datetime import datetime, timedelta

now = datetime.fromisoformat('2026-01-15T10:30:00+05:30')
start, end = api.bounds('last_month', now)
assert start.isoformat() == '2025-12-01T00:00:00+05:30'
assert end == api.bounds('this_month', now)[0]
assert api.bounds('rolling', now, 7) == (now - timedelta(days=7), now)
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/history.py line 11](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/history.py#L11) by Rashen Anupama (4Raisan). Inventory T269 · [MIT license](../../LICENSE).
