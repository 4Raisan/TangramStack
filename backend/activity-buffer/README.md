<h1><img src="assets/banner.svg" width="100%" alt="Recent Activity Buffer"></h1>

Keep a bounded stream of recent events and expose a snapshot for the UI.

![Activity → Lock → Buffer → Snapshot](assets/architecture.svg)

## Use in your project

Copy [activity_buffer.py](activity_buffer.py) into your project. Use one buffer per process. Pass plain, redacted dictionaries. Snapshot returns independent copies ordered from oldest to newest. Restarting clears the buffer.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import activity_buffer as api

log = api.Activity(2)
for name in ['open', 'read', 'close']:
    log.record({'event': name})
log.snapshot()[0]['event'] = 'edited'
assert [row['event'] for row in log.snapshot()] == ['read', 'close']
print('Passed')
```

## Source

Adapted from [Cosplay · internal/proxy/activity.go line 42](https://github.com/4Raisan/Cosplay/blob/52cf7d578a805c4539406e41469fd45444169cdd/internal/proxy/activity.go#L42) by Rashen Anupama (4Raisan). Inventory T143 · [MIT license](../../LICENSE).
