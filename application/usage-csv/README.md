<h1><img src="assets/banner.svg" width="100%" alt="Usage CSV Export"></h1>

Write queried usage records to a CSV file for a chosen time range and grouping.

![Query → Rows → Labels → Output](assets/architecture.svg)

## Use in your project

Copy [usage_csv.py](usage_csv.py) into your project. Inject a query returning label, download bytes and upload bytes. Pass an open text stream with newline="" and UTF-8 encoding. This streams rows, so use temporary output if you need all-or-nothing publication.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import usage_csv as api

import csv
from io import StringIO

output = StringIO()
def query(start, end, group):
    assert (start, end, group) == (0, 10, 'network')
    return [(' =1+1', 10, 20), ('a,b', 2, 4)]

assert api.write_usage(output, query, 0, 10, 'network') == 2
output.seek(0)
assert list(csv.reader(output))[1:] == [["' =1+1", '10', '20'], ['a,b', '2', '4']]
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/history.py line 185](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/history.py#L185) by Rashen Anupama (4Raisan). Inventory T199 · [MIT license](../../LICENSE).
