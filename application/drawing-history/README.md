<h1><img src="assets/banner.svg" width="100%" alt="Bounded Drawing History"></h1>

Limit stored canvas snapshots and discard redo history after a new drawing action.

![Canvas → Edit → History → Canvas](assets/architecture.svg)

## Use in your project

Copy [drawing_history.py](drawing_history.py) into your project. Pass serializable drawing state including selection. Commit once per completed gesture. Stop active dragging before undo. The limit counts snapshots, so choose it with drawing size in mind.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import drawing_history as api

h = api.History([], limit=1)
h.commit([1])
h.commit([1, 2])
assert h.step() == h.step() == [1]
assert h.step(redo=True) == [1, 2]
h.step()
h.commit([3])
assert h.step(redo=True) == [3]
print('Passed')
```

## Source

Adapted from WB_Cam · `app.js` line 18 by Rashen Anupama (4Raisan). Inventory T282 · [MIT license](../../LICENSE).
