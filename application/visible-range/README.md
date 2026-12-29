<h1><img src="assets/banner.svg" width="100%" alt="Visible Range Selection"></h1>

Extend a selection in filtered display order and end incomplete gestures on pointer cancellation.

![View → Gesture → Slice → Selection](assets/architecture.svg)

## Use in your project

Copy [visible_range.py](visible_range.py) into your project. Pass unique IDs in display order. Store the returned anchor for drag updates. Pass cancelled=True to clear the gesture. A filtered-out anchor restarts selection at the target.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import visible_range as api

order = [9, 3, 5]
assert api.select(order, 5, 9) == (5, order)
assert api.select(order, 6, 3) == (3, [3])
assert api.select(order, 9, 3, cancelled=True) == (None, [])
print('Passed')
```

## Source

Adapted from Vision · `app.js` line 856 by Rashen Anupama (4Raisan). Inventory T272 · [MIT license](../../LICENSE).
