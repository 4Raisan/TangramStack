<h1><img src="assets/banner.svg" width="100%" alt="Worker Watchdog"></h1>

Combine cancellation, a deadline and inactivity into a reason for stopping or continuing a worker.

![Process state → Cancellation → Time limits → Stop reason](assets/architecture.svg)

## Use in your project

Copy [worker_watchdog.py](worker_watchdog.py) into your project. Use monotonic timestamps in seconds from one clock. Set idle to zero to disable idle checks. The caller performs cancellation and collects the child exit status.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import worker_watchdog as api

state = dict(running=True, cancelled=False, now=10, deadline=20, heartbeat=5)
assert api.verdict(**state, idle=5) == 'idle'
assert api.verdict(**state) == 'continue'
assert api.verdict(**dict(state, cancelled=True, now=22)) == 'cancelled'
print('Passed')
```

## Source

Adapted from [J.E.A.N. · crates/jean-acp/src/watchdog.rs line 63](https://github.com/4Raisan/J.E.A.N./blob/3b34089c83e70cae16f4f1997b3d69f73fbb18b0/crates/jean-acp/src/watchdog.rs#L63) by Rashen Anupama (4Raisan). Inventory T150 · [MIT license](../../LICENSE).
