<h1><img src="assets/banner.svg" width="100%" alt="Screen Edge Trigger"></h1>

Detect a pointer entering a narrow edge zone while ignoring points outside the selected monitor.

![Pointer → Monitor → Trigger → Host](assets/architecture.svg)

## Use in your project

Copy [screen_edge_trigger.py](screen_edge_trigger.py) into your project. Pass a pointer position and monitor bounds in the same screen coordinates. Right and bottom boundaries are exclusive. The top trigger is centered and limited by width. Static mode allows any point inside the monitor. Track the previous result in the host for entry-only notifications.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import screen_edge_trigger as api

rect = (-1200, -20, 0, 800)
assert api.edge_triggered('Left edge', (-1200, 10), rect)
assert api.edge_triggered('Right edge', (-1, 10), rect)
assert not api.edge_triggered('Right edge', (0, 10), rect)
assert api.edge_triggered('Top middle', (-600, -17), rect)
assert not api.edge_triggered('Top middle', (-1000, -17), rect)
assert not api.edge_triggered('Top middle', (-600, -16), rect)
assert api.edge_triggered('Static', (-200, 30), rect)
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/desktop.py line 94](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/desktop.py#L94) by Rashen Anupama (4Raisan). Inventory T185 · [MIT license](../../LICENSE).
