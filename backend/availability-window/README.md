<h1><img src="assets/banner.svg" width="100%" alt="Availability Window Check"></h1>

Require the entire proposed booking to fit inside one availability window.

![Booking → Normalize → Windows → Decision](assets/architecture.svg)

## Use in your project

Copy [availability_window.py](availability_window.py) into your project. Pass timezone-aware datetimes for one resource. Expand recurring schedules before calling. Adjacent windows stay separate and the booking may finish exactly at closing time. Check competing reservations separately.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import availability_window as api

from datetime import datetime, timezone

def hour(h):
    return datetime(2026, 1, 1, h, tzinfo=timezone.utc)

windows = [(hour(8), hour(10)), (hour(10), hour(12))]
assert api.available(hour(9), hour(10), windows)
assert not api.available(hour(9), hour(11), windows)
assert not api.available(hour(10), hour(10), windows)
print('Passed')
```

## Source

Adapted from [Sprinkle · src/lib/bookings.ts line 58](https://github.com/4Raisan/Sprinkle/blob/46decd97a0d163bc147eaf8f6d288a10ad9462af/src/lib/bookings.ts#L58) by Rashen Anupama (4Raisan). Inventory T110 · [MIT license](../../LICENSE).
