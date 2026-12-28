<h1><img src="assets/banner.svg" width="100%" alt="Data Precision Notice"></h1>

Tell the reader when a chart includes coarse legacy records or minute buckets.

![Chart range → Legacy days → Resolution → Chart](assets/architecture.svg)

## Use in your project

Copy [precision_notice.py](precision_notice.py) into your project. Pass timezone-aware instants and legacy dates recorded in the specified reporting timezone. The range excludes its end. Display the returned text near the chart to explain partial-day totals.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import precision_notice as api

from datetime import datetime, timedelta, timezone

start = datetime(2026, 1, 1, tzinfo=timezone.utc)
end = start + timedelta(days=1)
assert 'daily' in api.notice(start, end, [start.date()])
assert 'one-minute' in api.notice(start, end, [end.date()])
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/history.py line 175](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/history.py#L175) by Rashen Anupama (4Raisan). Inventory T198 · [MIT license](../../LICENSE).
