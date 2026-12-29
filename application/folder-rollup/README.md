<h1><img src="assets/banner.svg" width="100%" alt="Folder Size Rollup"></h1>

Accumulate file counts, folder counts and bytes from children to parents after a scan.

![Folders → Reverse → Accumulate → Totals](assets/architecture.svg)

## Use in your project

Copy [folder_rollup.py](folder_rollup.py) into your project. Supply (parent index, direct bytes, direct files) in parent-first order. Use None for each root. Results preserve input order and count the folder itself. Exclude linked duplicates during scanning.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import folder_rollup as api

rows = [(None, 2, 1), (0, 10, 2), (1, 3, 1), (0, 5, 1)]
assert api.totals(rows) == [(20, 5, 4), (13, 3, 2), (3, 1, 1), (5, 1, 1)]
assert api.totals([]) == []
try:
    api.totals([(0, 1, 1)])
except ValueError:
    pass
else:
    raise AssertionError('Self reference')
print('Passed')
```

## Source

Adapted from Nivini · `src/storage_scanner.cpp` line 504 by Rashen Anupama (4Raisan). Inventory T295 · [MIT license](../../LICENSE).
