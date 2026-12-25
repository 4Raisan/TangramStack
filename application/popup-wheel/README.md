<h1><img src="assets/banner.svg" width="100%" alt="Popup Wheel Forwarding"></h1>

Route mouse wheel messages into the open owner-drawn list.

![Wheel message → Popup → Wheel delta → List](assets/architecture.svg)

## Use in your project

Copy [popup_wheel.py](popup_wheel.py) into your project. Call from a Windows message filter with the visible popup bounds and cursor position in screen pixels. When the function returns True, consume the original message to avoid double scrolling.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import popup_wheel as api

events = []
bounds = (-100, 0, 0, 200)
assert api.forward(522, 0xff880000, (-20, 4), bounds, events.append)
assert not api.forward(522, 0, (0, 4), bounds, events.append)
assert events == [-120]
print('Passed')
```

## Source

Adapted from [Hannah · src/ModernControls.cs line 889](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/ModernControls.cs#L889) by Rashen Anupama (4Raisan). Inventory T071 · [MIT license](../../LICENSE).
