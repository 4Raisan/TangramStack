<h1><img src="assets/banner.svg" width="100%" alt="Scroll Selection Into View"></h1>

Adjust list offset just enough to keep the selected row visible.

![Selection → Bounds → Viewport → Offset](assets/architecture.svg)

## Use in your project

Copy [scroll_selection.py](scroll_selection.py) into your project. Use a fixed-height list. Pass dimensions and offset in the same units. A row taller than the viewport aligns to its top. An invalid index only clamps the existing offset.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import scroll_selection as api

assert api.reveal(6, 10, 20, 80, 0) == 60
assert api.reveal(2, 10, 20, 80, 60) == 40
assert api.reveal(3, 10, 20, 80, 40) == 40
assert api.reveal(-1, 0, 20, 80, 200) == 0
print('Passed')
```

## Source

Adapted from [Hannah · src/ModernControls.cs line 676](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/ModernControls.cs#L676) by Rashen Anupama (4Raisan). Inventory T070 · [MIT license](../../LICENSE).
