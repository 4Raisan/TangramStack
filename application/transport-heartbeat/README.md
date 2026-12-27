<h1><img src="assets/banner.svg" width="100%" alt="Transport Heartbeat"></h1>

Track the latest activity and report how long a connection has been silent.

![Open → Traffic → Monitor → Policy](assets/architecture.svg)

## Use in your project

Copy [transport_heartbeat.py](transport_heartbeat.py) into your project. Create one instance per connection and call beat on received bytes. Use a monotonic clock in seconds. Let your connection manager decide when to reconnect.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import transport_heartbeat as api

ticks = iter([10, 13, 15, 16])
connection = api.Heartbeat(lambda: next(ticks))
assert connection.silent_for() == 3
connection.beat()
assert connection.silent_for() == 1
print('Passed')
```

## Source

Adapted from [J.E.A.N. · crates/jean-acp/src/frames.rs line 551](https://github.com/4Raisan/J.E.A.N./blob/3b34089c83e70cae16f4f1997b3d69f73fbb18b0/crates/jean-acp/src/frames.rs#L551) by Rashen Anupama (4Raisan). Inventory T149 · [MIT license](../../LICENSE).
