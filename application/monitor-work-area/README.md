<h1><img src="assets/banner.svg" width="100%" alt="Monitor Work Area"></h1>

Get the usable physical bounds of the monitor containing a Tk window, excluding reserved desktop space.

![Window → Monitor → Work bounds → Layout](assets/architecture.svg)

## Use in your project

Copy [monitor_work_area.py](monitor_work_area.py) into your project. Windows only. Pass a live top-level HWND from your GUI. Call on a per-monitor DPI-aware thread for physical pixels. Retry after restoration if the window is minimized. The example uses the desktop handle without moving windows.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import monitor_work_area as api

import ctypes as c

desktop = c.WinDLL('user32').GetDesktopWindow
desktop.restype = c.c_void_p
left, top, right, bottom = api.work_area(desktop())
assert left < right and top < bottom
assert api.work_area(None) is None
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/desktop.py line 199](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/desktop.py#L199) by Rashen Anupama (4Raisan). Inventory T078 · [MIT license](../../LICENSE).
