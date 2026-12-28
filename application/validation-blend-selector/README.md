<h1><img src="assets/banner.svg" width="100%" alt="Validation Blend Selector"></h1>

Score candidate weights on validation predictions and retain the score table with the chosen weight.

![Validation → Blend → Score → Select](assets/architecture.svg)

## Use in your project

Copy [validation_blend_selector.py](validation_blend_selector.py) into your project. Use aligned positive-class probabilities and binary labels from validation. Freeze the returned weight before scoring held-out test data. Ties favor accuracy, positive F1, then proximity to an even blend. Macro F1 includes classes present in labels or predictions.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import validation_blend_selector as api

best, table = api.select_weights([0, 1], [0.1, 0.9], [0.9, 0.1], [0, 0.5, 1])
assert [row['macro_f1'] for row in table] == [0, 1/3, 1]
assert best['weight'] == 1 and best['accuracy'] == 1
best, _ = api.select_weights([0, 1], [0, 1], [0, 1])
assert best['weight'] == 0.5
print('Passed')
```

## Source

Adapted from [DisasterWatch · src/disasterwatch/ensemble.py line 22](https://github.com/4Raisan/DisasterWatch/blob/0616cecb63847b350cfae42ec127819b179c3496/src/disasterwatch/ensemble.py#L22) by Rashen Anupama (4Raisan). Inventory T214 · [MIT license](../../LICENSE).
