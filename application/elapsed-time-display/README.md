<h1><img src="assets/banner.svg" width="100%" alt="Elapsed-Time Display"></h1>

Measure an operation using a performance counter and format the result to two decimal places.

![Operation → Clock → Result → Label](assets/architecture.svg)

## Use in your project

Copy [elapsed_time_display.py](elapsed_time_display.py) into your project. Pass a no-argument callable or bind its inputs in advance with functools.partial. Return values travel alongside the formatted time. The timer covers synchronous wall-clock duration including waits. Exceptions from the operation propagate.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import elapsed_time_display as api

from unittest.mock import Mock

clock = Mock(side_effect=[3.0, 4.234])
action = Mock(return_value={'saved': 2})
assert api.time_action(action, clock) == ({'saved': 2}, '1.23 s')
action.assert_called_once_with()
assert clock.call_count == 2
print('Passed')
```

## Source

Adapted from [py-Libraries · 5. Use_time_Module.py line 16](https://github.com/4Raisan/py-Libraries/blob/719ced895edee1b6804870a8c74de4e38b37bfee/5.%20Use_time_Module.py#L16) by Rashen Anupama (4Raisan). Inventory T235 · [MIT license](../../LICENSE).
