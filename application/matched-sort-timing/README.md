<h1><img src="assets/banner.svg" width="100%" alt="Matched Sort Timing"></h1>

Clone one input for each algorithm and time the sorts separately.

![Input → Copy → Measure → Report](assets/architecture.svg)

## Use in your project

Copy [matched_sort_timing.py](matched_sort_timing.py) into your project. Pass sortable immutable values and named in-place sort callbacks. Each run gets a fresh shallow copy. Setup and correctness checks sit outside the timings. Use comparable workloads and control host load before using measurements to make performance claims.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import matched_sort_timing as api

original = [3, 1, 2, 1]
seen = []

def tracked(items):
    seen.append(items.copy())
    items.sort()

ticks = iter([0, 6, 6, 9, 10, 14, 15, 20])
result = api.compare_sorts(original, {'a': tracked, 'b': tracked}, 1, 2, lambda: next(ticks))
assert result == {'a': dict(samples_ns=[6, 4], median_ns=5),
                  'b': dict(samples_ns=[3, 5], median_ns=4)}
assert seen == [[3, 1, 2, 1]] * 6 and original == [3, 1, 2, 1]
print('Passed')
```

## Source

Adapted from [Smart-City-Algorithms · src/Module_03/PerformanceAnalyzer.java line 66](https://github.com/4Raisan/Smart-City-Algorithms/blob/8d154f2005fe818e5937136c2f30905d4ff37766/src/Module_03/PerformanceAnalyzer.java#L66) by Rashen Anupama (4Raisan). Inventory T225 · [MIT license](../../LICENSE).
