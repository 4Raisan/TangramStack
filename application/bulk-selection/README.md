<h1><img src="assets/banner.svg" width="100%" alt="Tri-State Bulk Selection"></h1>

Keep a master checkbox in sync with none, some or all eligible rows.

![Rows → Selection → Master → Action](assets/architecture.svg)

## Use in your project

Copy [bulk_selection.py](bulk_selection.py) into your project. Pass eligible IDs after filtering out disabled rows. Apply the state to the master checkbox and preserve selections on other pages when toggling.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import bulk_selection as api

assert api.state([1, 2], {1})['indeterminate']
assert api.state([], {5})['disabled']
assert api.state([1], {1, 5})['checked']
assert api.toggle([1, 2], {1, 5}, False) == {5}
assert api.toggle([1, 2], {5}, True) == {1, 2, 5}
print('Passed')
```

## Source

Adapted from Codex Model Atlas · `index.html` line 68 by Rashen Anupama (4Raisan). Inventory T290 · [MIT license](../../LICENSE).
