<h1><img src="assets/banner.svg" width="100%" alt="Transfer Progress"></h1>

Combine cumulative stream counts into one byte total and track unknown sizes.

![Stream updates → Replace counts → Sum bytes → UI progress](assets/architecture.svg)

## Use in your project

Copy [transfer_progress.py](transfer_progress.py) into your project. Register every stream up front with an exact total or None. Pass cumulative byte counts, including the final count on completion. Show indeterminate progress while any size is unknown.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import transfer_progress as api

progress = api.Progress({'video': 100, 'audio': None})
assert progress.update('video', 40) == (40, None)
assert progress.update('video', 50) == (50, None)
assert progress.update('audio', 10, finished=True) == (60, 110)
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/engine.py line 172](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/engine.py#L172) by Rashen Anupama (4Raisan). Inventory T085 · [MIT license](../../LICENSE).
