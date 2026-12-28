<h1><img src="assets/banner.svg" width="100%" alt="Single-Item Inference Timer"></h1>

Time repeated individual predictions and report their median separately from training time.

![Predictor → Warm up → Measure → Report](assets/architecture.svg)

## Use in your project

Copy [single_item_inference_timer.py](single_item_inference_timer.py) into your project. Pass a fitted predict callback accepting a batch of one item. The durations include work inside the callback. Synchronize asynchronous accelerators inside the callback if the result should include device execution. Use a separate measurement for training.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import single_item_inference_timer as api

calls = []
ticks = iter([0, 3, 4, 5, 6, 8])
result = api.time_prediction(calls.append, 'sample', 2, 3, lambda: next(ticks))
assert calls == [['sample']] * 5
assert result == dict(seconds=[3, 1, 2], median_seconds=2, min_seconds=1, max_seconds=3)
print('Passed')
```

## Source

Adapted from [DisasterWatch · src/disasterwatch/classical.py line 51](https://github.com/4Raisan/DisasterWatch/blob/0616cecb63847b350cfae42ec127819b179c3496/src/disasterwatch/classical.py#L51) by Rashen Anupama (4Raisan). Inventory T215 · [MIT license](../../LICENSE).
