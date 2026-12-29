<h1><img src="assets/banner.svg" width="100%" alt="Relative Comparison Bars"></h1>

Scale bar lengths against a shared maximum so values remain comparable across rows.

![Series → Scale → Normalize → Chart](assets/architecture.svg)

## Use in your project

Copy [comparison_bars.py](comparison_bars.py) into your project. Apply widths to a single comparison group. Show the raw numbers alongside the bars. Missing values stay None and a zero-only series produces empty bars.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import comparison_bars as api

assert api.widths([1, 4, None]) == [25, 100, None]
assert api.widths([0, 0]) == [0, 0]
assert api.widths([]) == []
print('Passed')
```

## Source

Adapted from Codex Model Atlas · `index.html` line 91 by Rashen Anupama (4Raisan). Inventory T292 · [MIT license](../../LICENSE).
