<h1><img src="assets/banner.svg" width="100%" alt="CSV Formula Guard"></h1>

Prefix formula-like spreadsheet labels even when whitespace or control characters precede the formula.

![Text label → Skip whitespace → Check prefix → CSV writer](assets/architecture.svg)

## Use in your project

Copy [csv_cell.py](csv_cell.py) into your project. Apply to untrusted text fields before csv.writer handles quoting. Keep typed numeric fields separate. Spreadsheet import rules differ, so test the receiving application and avoid re-saving as untyped CSV.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import csv_cell as api

import csv
from io import StringIO

out = StringIO()
csv.writer(out).writerow([api.cell('\t=1+1'), api.cell('a,b'), 3])
assert next(csv.reader(StringIO(out.getvalue()))) == ["'\t=1+1", 'a,b', '3']
assert api.cell('normal') == 'normal'
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/history.py line 192](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/history.py#L192) by Rashen Anupama (4Raisan). Inventory T244 · [MIT license](../../LICENSE).
