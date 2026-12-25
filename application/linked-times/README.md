<h1><img src="assets/banner.svg" width="100%" alt="Linked Time Fields"></h1>

Move the end clock when the start catches it and flag invalid time ranges.

![Start changes → End field → Validation → Selection](assets/architecture.svg)

## Use in your project

Copy [linked_times.py](linked_times.py) into your project. Use follow when editing the start. Call interval on submit to reject zero duration and reversed spans. Hours are elapsed time and may exceed 23.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import linked_times as api

assert api.follow('0:01:00', '0:00:30') == '0:01:00'
assert api.interval('0:00:20', '0:01:00') == (20, 60)
for end in ['0:00:00', '0:60:00']:
    try:
        api.interval('0:00:00', end)
    except ValueError:
        continue
    raise AssertionError(end)
print('Passed')
```

## Source

Adapted from [YT-Duo · native/src/split_time.rs line 38](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/native/src/split_time.rs#L38) by Rashen Anupama (4Raisan). Inventory T082 · [MIT license](../../LICENSE).
