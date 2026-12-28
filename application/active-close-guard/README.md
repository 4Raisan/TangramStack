<h1><img src="assets/banner.svg" width="100%" alt="Active Work Close Guard"></h1>

Cancel a native window close while a job is active and save state when it is safe to exit.

![Window → Jobs → State → Host](assets/architecture.svg)

## Use in your project

Copy [active_close_guard.py](active_close_guard.py) into your project. Call synchronously from the UI close handler with job starts suspended. Cancel the native close first, then allow it only after a successful save. Save errors propagate with the window still open.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import active_close_guard as api

events = []
def request(active):
    return api.request_close(lambda: events.append('cancel'), lambda: active,
                             lambda: events.append('save'), lambda: events.append('close'),
                             lambda message: events.append('notice'))

assert not request(True)
assert events == ['cancel', 'notice']
assert request(False)
assert events[-3:] == ['cancel', 'save', 'close']
print('Passed')
```

## Source

Adapted from [YT-Duo · native/src/main.rs line 2063](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/native/src/main.rs#L2063) by Rashen Anupama (4Raisan). Inventory T237 · [MIT license](../../LICENSE).
