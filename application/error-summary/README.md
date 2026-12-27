<h1><img src="assets/banner.svg" width="100%" alt="Plain-Language Error Summary"></h1>

Map technical failures to a short title and user-facing explanation while keeping details available.

![Exception → Category → Guidance → UI](assets/architecture.svg)

## Use in your project

Copy [error_summary.py](error_summary.py) into your project. Call inside an exception handler. Show the title and guidance to the user. Keep the original exception in the handler for protected diagnostics. Pass wifi=True only for wireless operations.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import error_summary as api

assert api.explain(TimeoutError())[0] == 'Request timed out'
assert api.explain(PermissionError())[0] == 'Access denied'
stopped = OSError()
stopped.winerror = 1062
assert api.explain(stopped, wifi=True)[0] == 'Wi-Fi unavailable'
assert 'private' not in str(api.explain(Exception('private')))
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/errors.py line 5](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/errors.py#L5) by Rashen Anupama (4Raisan). Inventory T191 · [MIT license](../../LICENSE).
