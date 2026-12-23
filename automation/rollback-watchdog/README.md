<h1><img src="assets/banner.svg" width="100%" alt="Configuration Rollback"></h1>

Restore a pending configuration after timeout only if its transaction still owns the change.

![Pending change → Poll journal → Check ownership → Restore snapshot](assets/architecture.svg)

## Use in your project

Copy [rollback_watchdog.py](rollback_watchdog.py) into your project. Run in an independent process before applying the change. Persist a unique transaction ID and snapshot first. The restore callback must atomically confirm the pending ID under the same lock used to commit changes.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import rollback_watchdog as api

state = {'transaction': 'a', 'state': 'pending'}
def restore(token):
    if state == {'transaction': token, 'state': 'pending'}:
        state['state'] = 'restored'
        return True
    return False

assert not api.watchdog('b', state.copy, restore, timeout=0)
assert api.watchdog('a', state.copy, restore, timeout=0)
assert state['state'] == 'restored'
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/dns.py line 246](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/dns.py#L246) by Rashen Anupama (4Raisan). Inventory T196 · [MIT license](../../LICENSE).
