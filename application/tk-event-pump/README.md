<h1><img src="assets/banner.svg" width="100%" alt="Tk Worker Event Pump"></h1>

Poll background results from the GUI loop so worker work stays separate from widget updates.

![Workers → Tk timer → Dispatch → Reschedule](assets/architecture.svg)

## Use in your project

Copy [tk_event_pump.py](tk_event_pump.py) into your project. Call start on the Tk thread. Workers should put zero-argument callables into a thread-safe queue. Supply a non-throwing error reporter and call stop before destroying the root. Keep callbacks short.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import tk_event_pump as api

from queue import Queue
from unittest.mock import Mock

root, queue, results = Mock(), Queue(), []
queue.put(lambda: 1 / 0)
queue.put(lambda: results.append('ready'))
stop = api.start(root, queue, lambda exc: results.append(type(exc)))
root.after.call_args.args[1]()
assert results == [ZeroDivisionError, 'ready']
stop()
root.after_cancel.assert_called_once()
print('Passed')
```

## Source

Adapted from [PyPack · pypack_setup.py line 1185](https://github.com/4Raisan/PyPack/blob/791ba07197c761e2dd9dcdfcb83470dab149586e/pypack_setup.py#L1185) by Rashen Anupama (4Raisan). Inventory T135 · [MIT license](../../LICENSE).
