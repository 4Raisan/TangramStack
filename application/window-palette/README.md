<h1><img src="assets/banner.svg" width="100%" alt="Windows Title Bar Palette"></h1>

Apply title bar appearance through Windows DWM alongside the app palette.

![App theme → Convert → DWM → Result](assets/architecture.svg)

## Use in your project

Copy [window_palette.py](window_palette.py) into your project. Pass a live Windows HWND after creation and on theme changes. A zero result means success for that property. Older systems can reject individual attributes, so retain native defaults when unsupported. The example injects a writer and leaves actual windows untouched.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import window_palette as api

from ctypes import cast, POINTER, c_uint32

values = {}
def record(hwnd, key, pointer, size):
    assert hwnd == 7 and size == 4
    values[key] = cast(pointer, POINTER(c_uint32)).contents.value
    return -1 if key == 36 else 0

status = api.apply(7, True, (1, 2, 3), (255, 255, 255), record)
assert values == {20: 1, 35: 0x030201, 36: 0xffffff}
assert status == {20: 0, 35: 0, 36: -1}
print('Passed')
```

## Source

Adapted from [Hannah · src/ModernControls.cs line 207](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/ModernControls.cs#L207) by Rashen Anupama (4Raisan). Inventory T067 · [MIT license](../../LICENSE).
