<h1><img src="assets/banner.svg" width="100%" alt="Small-Screen Recovery"></h1>

Recheck the available workspace and shrink minimum dimensions or move the window back after display changes.

![Display change → Bound minimum → Resize and move → Visible window](assets/architecture.svg)

## Use in your project

Copy [workspace_recovery.py](workspace_recovery.py) into your project. Supply window and workspace rectangles as (x, y, width, height). Set the returned minimum before applying geometry. Recompute after monitor removal or a work-area change.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import workspace_recovery as api

minimum, bounds = api.recover((1300, 50, 1024, 800), (0, 0, 640, 480))
assert minimum == (640, 480)
assert bounds == (0, 0, 640, 480)
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/desktop.py line 125](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/desktop.py#L125) by Rashen Anupama (4Raisan). Inventory T183 · [MIT license](../../LICENSE).
