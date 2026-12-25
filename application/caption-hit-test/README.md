<h1><img src="assets/banner.svg" width="100%" alt="Caption Hit Testing"></h1>

Identify the draggable title strip in a custom Windows frame while keeping controls interactive.

![Native result → Client point → Controls → Caption](assets/architecture.svg)

## Use in your project

Copy [caption_hit_test.py](caption_hit_test.py) into your project. Use the default WM_NCHITTEST result first. Convert the pointer to client coordinates before calling. Update exclusion rectangles on layout changes so controls keep their normal behavior.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import caption_hit_test as api

strip = (0, 0, 400, 32)
controls = [(360, 0, 400, 32)]
assert api.hit_test(1, (30, 16), strip, controls) == 2
assert api.hit_test(1, (360, 16), strip, controls) == 1
assert api.hit_test(10, (0, 3), strip, controls) == 10
print('Passed')
```

## Source

Adapted from [YT-Duo · native/src/window_chrome.rs line 22](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/native/src/window_chrome.rs#L22) by Rashen Anupama (4Raisan). Inventory T081 · [MIT license](../../LICENSE).
