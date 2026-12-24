<h1><img src="assets/banner.svg" width="100%" alt="Single Instance Signal"></h1>

Use a named mutex and show signal to bring the existing window back when launched again.

![Launch → Event → Mutex → Activate](assets/architecture.svg)

## Use in your project

Copy [instance_signal.py](instance_signal.py) into your project. Windows only. Use a stable, app-specific name. Keep the context open for the lifetime of the first window and poll the returned callback from a UI timer to restore it. A second launch receives None and should exit. Signals may coalesce. The mutex marks presence within one session, without authenticating the sender.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import instance_signal as api

import uuid

name = 'example.' + uuid.uuid4().hex
with api.instance(name) as poll:
    assert not poll()
    with api.instance(name) as other:
        assert other is None
    assert poll() and not poll()
with api.instance(name) as restarted:
    assert restarted is not None
print('Passed')
```

## Source

Adapted from [Hannah · src/Program.cs line 22](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/Program.cs#L22) by Rashen Anupama (4Raisan). Inventory T065 · [MIT license](../../LICENSE).
