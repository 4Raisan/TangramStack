<h1><img src="assets/banner.svg" width="100%" alt="Rounded Native Window Region"></h1>

Apply a round-rectangle region after a size change and release the GDI object if Windows rejects it.

![Resize → GDI → Windows → Ownership](assets/architecture.svg)

## Use in your project

Copy [rounded_window.py](rounded_window.py) into your project. Windows only. Call from your resize handler using the outer window handle and physical pixel dimensions. Recalculate the diameter on DPI changes. A successful call transfers ownership to Windows. The example simulates both outcomes.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import rounded_window as api

released = []
for success in (True, False):
    native = (lambda *args: 42, lambda *args: success, released.append)
    assert api.apply(1, 640, 480, 24, native=native) == success
assert released == [42]
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/desktop.py line 139](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/desktop.py#L139) by Rashen Anupama (4Raisan). Inventory T243 · [MIT license](../../LICENSE).
