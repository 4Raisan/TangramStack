<h1><img src="assets/banner.svg" width="100%" alt="Content-Driven Window Height"></h1>

Adapt the native window to content while respecting a monitor-based height limit.

![Layout → Monitor → Height → Resize](assets/architecture.svg)

## Use in your project

Copy [content_height.py](content_height.py) into your project. Pass the measured content height after layout in the same units as the work area. Resize only for a numeric result. Use scrolling when the content exceeds the available space.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import content_height as api

assert api.desired_height(999, 800, 600) == 752
assert api.desired_height(200, 800, 200) is None
assert api.desired_height(40, 180, 400) == 132
print('Passed')
```

## Source

Adapted from [YT-Duo · native/src/main.rs line 2033](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/native/src/main.rs#L2033) by Rashen Anupama (4Raisan). Inventory T077 · [MIT license](../../LICENSE).
