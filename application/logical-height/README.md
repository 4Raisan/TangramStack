<h1><img src="assets/banner.svg" width="100%" alt="Logical Monitor Height"></h1>

Convert physical monitor height into Tk layout units using the current window scale.

![Work area → Window → Scale → Layout](assets/architecture.svg)

## Use in your project

Copy [logical_height.py](logical_height.py) into your project. Measure the same window in physical pixels and toolkit units without moving it between reads. Recalculate after a DPI change. This conversion is for heights, not global positions.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import logical_height as api

assert api.logical_height((0, -1080, 1920, 0), 900, 600) == 720
assert api.logical_height((0, 40, 1920, 1080), 500, 500) == 1040
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/desktop.py line 211](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/desktop.py#L211) by Rashen Anupama (4Raisan). Inventory T079 · [MIT license](../../LICENSE).
