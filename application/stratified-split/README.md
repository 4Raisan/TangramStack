<h1><img src="assets/banner.svg" width="100%" alt="Repeatable Stratified Split"></h1>

Use a fixed seed and label proportions to create comparable train, validation and test sets.

![Labelled rows → Shuffle → Allocate → Return](assets/architecture.svg)

## Use in your project

Copy [stratified_split.py](stratified_split.py) into your project. Pass labels in stable row order and exact train, validation and test sizes that sum to the row count. Apply the returned indices to source rows. Rare classes can be absent from a small split. Deduplicate or group related records before splitting to prevent leakage.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import stratified_split as api

labels = ['wet'] * 12 + ['dry'] * 8
train, val, test = api.split_indices(labels, (10, 5, 5), seed=7)
assert (train, val, test) == api.split_indices(labels, (10, 5, 5), seed=7)
assert sorted(train + val + test) == list(range(20))
assert [(len(part), sum(labels[i] == 'wet' for i in part))
        for part in (train, val, test)] == [(10, 6), (5, 3), (5, 3)]
assert api.split_indices([], (0, 0, 0)) == ([], [], [])
print('Passed')
```

## Source

Adapted from [DisasterWatch · src/disasterwatch/data.py line 181](https://github.com/4Raisan/DisasterWatch/blob/0616cecb63847b350cfae42ec127819b179c3496/src/disasterwatch/data.py#L181) by Rashen Anupama (4Raisan). Inventory T213 · [MIT license](../../LICENSE).
