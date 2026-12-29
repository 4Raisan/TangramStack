<h1><img src="assets/banner.svg" width="100%" alt="Cancellation Deadline Policy"></h1>

Calculate the last permitted cancellation time for a scheduled booking.

![Booking → Notice → Deadline → Decision](assets/architecture.svg)

## Use in your project

Copy [cancellation_deadline.py](cancellation_deadline.py) into your project. Supply timezone-aware datetimes and a nonnegative timedelta. The returned UTC deadline is inclusive. Apply your ownership and booking-state rules separately.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import cancellation_deadline as api

from datetime import datetime, timedelta

start = datetime.fromisoformat('2026-12-29T12:00:00+05:30')
now = datetime.fromisoformat('2026-12-29T04:30:00+00:00')
notice = timedelta(hours=2)
assert api.cancellation(start, now, notice) == (now, True)
assert not api.cancellation(start, now + timedelta(seconds=1), notice)[1]
print('Passed')
```

## Source

Adapted from [Luxora · backend/src/services/scheduling.js line 59](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/src/services/scheduling.js#L59) by Rashen Anupama (4Raisan). Inventory T252 · [MIT license](../../LICENSE).
