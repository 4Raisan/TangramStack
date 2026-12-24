<h1><img src="assets/banner.svg" width="100%" alt="Minimum Notice Rule"></h1>

Decide whether a proposed start leaves enough lead time.

![Local start → Time zone → Lead time → Decision](assets/architecture.svg)

## Use in your project

Copy [minimum_notice.py](minimum_notice.py) into your project. Pass aware datetime values. Use zoneinfo to resolve business time zones and handle ambiguous or nonexistent wall times at input. The comparison uses elapsed time across daylight saving changes.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import minimum_notice as api

from datetime import datetime
now = datetime.fromisoformat('2026-05-01T08:00:00+05:30')
start = datetime.fromisoformat('2026-05-01T04:30:00+00:00')
assert api.allowed(start, 2, now)
assert not api.allowed(start, 3, now)
print('Passed')
```

## Source

Adapted from [Luxora · backend/src/services/scheduling.js line 49](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/services/scheduling.js#L49) by Rashen Anupama (4Raisan). Inventory T033 · [MIT license](../../LICENSE).
