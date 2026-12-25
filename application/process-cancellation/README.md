<h1><img src="assets/banner.svg" width="100%" alt="Child Process Cancellation"></h1>

Stop the active subprocess tree when a user cancels an installation.

![Start process → Cancel → Stop tree → Wait](assets/architecture.svg)

## Use in your project

Copy [process_cancellation.py](process_cancellation.py) into your project. Only cancel processes started by this helper. Pass a trusted executable and an argument list. Windows uses taskkill and POSIX uses an isolated process group. Detached children or children whose parent already exited may survive. The example cancels a short-lived test process.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import process_cancellation as api

import sys

child = api.launch([sys.executable, '-c', 'import time; time.sleep(20)'])
try:
    status = api.cancel(child)
    assert status != 0 and api.cancel(child) == status
finally:
    if child.poll() is None:
        child.kill()
        child.wait()
print('Passed')
```

## Source

Adapted from [PyPack · pypack_setup.py line 145](https://github.com/4Raisan/PyPack/blob/791ba07197c761e2dd9dcdfcb83470dab149586e/pypack_setup.py#L145) by Rashen Anupama (4Raisan). Inventory T129 · [MIT license](../../LICENSE).
