<h1><img src="assets/banner.svg" width="100%" alt="Segmented Clock Stepping"></h1>

Increment hours, minutes or seconds with carry through a bounded total-seconds value.

![Clock → Field → Step → Display](assets/architecture.svg)

## Use in your project

Copy [clock_stepping.py](clock_stepping.py) into your project. Keep total seconds as the source of truth. Pass a signed integer step count and a maximum duration. Format the returned hours, minutes and seconds separately for your UI.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import clock_stepping as api

assert api.step(3599, 'seconds', 1) == (3600, (1, 0, 0))
assert api.step(3600, 'minutes', -1) == (3540, (0, 59, 0))
assert api.step(0, 'hours', -1)[0] == 0
assert api.step(50, 'minutes', 1, maximum=60)[0] == 60
print('Passed')
```

## Source

Adapted from [YT-Duo · native/src/split_time.rs line 54](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/native/src/split_time.rs#L54) by Rashen Anupama (4Raisan). Inventory T248 · [MIT license](../../LICENSE).
