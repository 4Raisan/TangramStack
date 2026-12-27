<h1><img src="assets/banner.svg" width="100%" alt="Floating Panel Placement"></h1>

Anchor a compact panel to an edge or a saved position inside the chosen monitor.

![Work area → Panel → Clamp → Desktop](assets/architecture.svg)

## Use in your project

Copy [floating_panel_placement.py](floating_panel_placement.py) into your project. Pass the selected monitor work area as left, top, right, bottom and the panel size as width, height. Modes are Static, Left edge, Right edge, and Top middle. The function clamps the origin and leaves resizing an oversized panel to the caller.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import floating_panel_placement as api

rect = (-1600, 20, 0, 920)
assert api.panel_position('Right edge', (300, 200), rect) == (-308, 370)
assert api.panel_position('Top middle', (300, 200), rect) == (-950, 28)
assert api.panel_position('Static', (300, 200), rect, (20, -40)) == (-300, 20)
assert api.panel_position('Left edge', (1800, 1200), rect) == (-1600, 20)
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/desktop.py line 86](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/desktop.py#L86) by Rashen Anupama (4Raisan). Inventory T184 · [MIT license](../../LICENSE).
