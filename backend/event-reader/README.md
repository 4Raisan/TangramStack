<h1><img src="assets/banner.svg" width="100%" alt="Server-Sent Event Reader"></h1>

Iterate over streamed upstream events and forward complete payloads to a callback.

![HTTP body → Fields → Blank line → Consumer](assets/architecture.svg)

## Use in your project

Copy [event_reader.py](event_reader.py) into your project. Feed complete UTF-8 decoded lines, retaining blank boundaries. The callback receives event name and data. Limit individual line sizes in your network client. Reconnection and event IDs belong to the transport.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import event_reader as api

events = []
api.read_events([': ping', 'event: delta', 'data: a', 'data: b', '', 'data: partial'],
                lambda name, data: events.append((name, data)))
assert events == [('delta', 'a\nb')]
print('Passed')
```

## Source

Adapted from [Cosplay · internal/proxy/upstream.go line 250](https://github.com/4Raisan/Cosplay/blob/52cf7d578a805c4539406e41469fd45444169cdd/internal/proxy/upstream.go#L250) by Rashen Anupama (4Raisan). Inventory T146 · [MIT license](../../LICENSE).
