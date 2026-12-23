<h1><img src="assets/banner.svg" width="100%" alt="Window Capture Fallback"></h1>

Try isolated capture providers in order for the same selected window.

![Selected handle → Check visibility → Try providers → Frame or error](assets/architecture.svg)

## Use in your project

Copy [window_capture.py](window_capture.py) into your project. Inject window-only capture functions in preference order, such as Windows Graphics Capture then PrintWindow. Return None for an unsupported frame. Propagate permission errors. The host owns native handles and frame disposal.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import window_capture as api

providers = [('primary', lambda h: None), ('backup', lambda h: b'frame')]
assert api.capture(8, lambda h: h == 8, providers) == (b'frame', 'backup')
try:
    api.capture(8, lambda h: False, providers)
except RuntimeError as error:
    assert 'unavailable' in str(error)
else:
    raise AssertionError('Invalid window accepted')
print('Passed')
```

## Source

Adapted from [Hannah · src/WindowCapture.cs line 66](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/WindowCapture.cs#L66) by Rashen Anupama (4Raisan). Inventory T058 · [MIT license](../../LICENSE).
