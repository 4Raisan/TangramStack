<h1><img src="assets/banner.svg" width="100%" alt="Calendar Label Spacing"></h1>

Keep the newest month visible and leave enough horizontal space between earlier labels.

![Weeks → Months → Newest first → Labels](assets/architecture.svg)

## Use in your project

Copy [calendar_labels.py](calendar_labels.py) into your project. Pass ordered pairs of week dates and x coordinates. Measure the widest label in your font before calling. Coordinates start at zero and the newest month takes priority.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import calendar_labels as api

from datetime import date

weeks = [([date(2026, i, 1)], x) for i, x in [(1, 0), (2, 40), (3, 68)]]
positions = api.labels(weeks, 80, 30)
assert [x for x, label in positions] == [0, 50]
assert api.labels([], 80, 30) == []
print('Passed')
```

## Source

Adapted from [4Raisan · scripts/activity.py line 25](https://github.com/4Raisan/4Raisan/blob/dcf7b880785dbbc0a12bacf9ddedc26cfa9c1ab0/scripts/activity.py#L25) by Rashen Anupama (4Raisan). Inventory T200 · [MIT license](../../LICENSE).
