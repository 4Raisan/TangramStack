<h1><img src="assets/banner.svg" width="100%" alt="Counter Reset Detector"></h1>

Calculate rates from deltas and elapsed time.

![Counter sample → Elapsed time → Reset check → Rates per second](assets/architecture.svg)

## Use in your project

Copy [counter_rates.py](counter_rates.py) into your project. Supply per-interface (received, sent) byte totals and a monotonic timestamp. Missing interfaces lose their baseline. A decrease on either side resets both rates.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import counter_rates as api

meter = api.Rates()
assert meter.sample({'wifi': (4, 10)}, 1) == {}
assert meter.sample({'wifi': (8, 12)}, 3)['wifi'] == (2, 1)
assert meter.sample({'wifi': (1, 14)}, 4)['wifi'] == (0, 0)
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/traffic.py line 207](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/traffic.py#L207) by Rashen Anupama (4Raisan). Inventory T192 · [MIT license](../../LICENSE).
