<h1><img src="assets/banner.svg" width="100%" alt="Baseline Health Check"></h1>

Check connectivity and snapshot the adapter before attempting a settings change.

![Adapter → Connectivity → Snapshot → Rollback](assets/architecture.svg)

## Use in your project

Copy [baseline_health_check.py](baseline_health_check.py) into your project. Supply a bounded health probe and a read-only settings callback keyed by adapter ID. Each snapshot must include its stable id. Pass the saved original on subsequent changes to preserve the first rollback point. Hold your settings lock through this check and persist the returned copy before applying changes. The host owns recovery and post-change validation.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import baseline_health_check as api

from unittest.mock import Mock

settings = {'id': 'office', 'servers': ['192.0.2.1']}
read = Mock(return_value=settings)
try:
    api.baseline('office', lambda key: False, read)
except OSError:
    read.assert_not_called()
else:
    raise AssertionError('Unhealthy adapter accepted')

def healthy(key):
    return key == 'office'

saved = api.baseline('office', healthy, read)
settings['servers'][0] = '192.0.2.2'
assert saved['servers'] == ['192.0.2.1']
assert api.baseline('office', healthy, read, original=saved) == saved
try:
    api.baseline('guest', healthy, read, original=saved)
except ValueError:
    pass
else:
    raise AssertionError('Cross-adapter rollback accepted')
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/dns.py line 218](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/dns.py#L218) by Rashen Anupama (4Raisan). Inventory T195 · [MIT license](../../LICENSE).
