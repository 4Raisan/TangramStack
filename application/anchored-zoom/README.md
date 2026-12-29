<h1><img src="assets/banner.svg" width="100%" alt="Cursor-Centered Pan and Zoom"></h1>

Keep the board point under a cursor or moving pinch midpoint stable while clamping zoom.

![Gesture → Inverse → Limits → Viewport](assets/architecture.svg)

## Use in your project

Copy [anchored_zoom.py](anchored_zoom.py) into your project. Use a (scale, x offset, y offset) view in pixels. Pass a new midpoint for simultaneous pinch and pan, or omit it for mouse-wheel zoom.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import anchored_zoom as api

assert api.zoom((1, 0, 0), (2, 3), 2) == (2, -2, -3)
assert api.zoom((2, 1, 1), (3, 5), 8, (4, 8)) == (4, 0, 0)
print('Passed')
```

## Source

Adapted from WB_Cam · `board.js` line 69 by Rashen Anupama (4Raisan). Inventory T285 · [MIT license](../../LICENSE).
