<h1><img src="assets/banner.svg" width="100%" alt="Stroke Hit Testing"></h1>

Pick the topmost stroke by measuring point-to-segment distance including stroke width and dots.

![Pointer → Paths → Distance → Result](assets/architecture.svg)

## Use in your project

Copy [stroke_hit.py](stroke_hit.py) into your project. Pass strokes in painting order as (id, width, points) tuples. Use board units for all lengths. A single point is a dot. Increase padding for touch input.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import stroke_hit as api

layers = [('line', 2, [(0, 0), (10, 0)]), ('dot', 2, [(5, 0)])]
assert api.hit((5, 1), layers) == 'dot'
assert api.hit((3, 0), layers) == 'line'
assert api.hit((12, 0), layers) is None
print('Passed')
```

## Source

Adapted from WB_Cam · `board.js` line 11 by Rashen Anupama (4Raisan). Inventory T284 · [MIT license](../../LICENSE).
