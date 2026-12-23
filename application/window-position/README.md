<h1><img src="assets/banner.svg" width="100%" alt="Keep Windows On Screen"></h1>

Clamp placement after a panel expands and preserve negative coordinates on displays left of the primary.

![Window bounds → Monitor edges → Clamp origin → Move window](assets/architecture.svg)

## Use in your project

Copy [window_position.py](window_position.py) into your project. Pass (x, y, width, height) and (left, top, right, bottom) in the same units. Oversized windows align to the top left on the affected axis. Use workspace recovery to resize them.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import window_position as api

area = (-1280, 0, 0, 720)
assert api.position((-50, 690, 300, 200), area) == (-300, 520)
assert api.position((-900, 0, 500, 300), area) == (-900, 0)
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/desktop.py line 222](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/desktop.py#L222) by Rashen Anupama (4Raisan). Inventory T080 · [MIT license](../../LICENSE).
