<h1><img src="assets/banner.svg" width="100%" alt="Virtual Environment Creator"></h1>

Create an isolated Python environment and locate its interpreter for later package operations.

![New folder → Python → Interpreter → Caller](assets/architecture.svg)

## Use in your project

Copy [virtual_environment.py](virtual_environment.py) into your project. Choose a new directory in trusted storage. Requires the Python venv module and ensurepip when pip is enabled. On failure the incomplete directory is left for inspection. The offline check skips pip installation.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import virtual_environment as api

from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

with TemporaryDirectory() as tmp:
    python = api.create(Path(tmp, 'env'), with_pip=False)
    subprocess.run([python, '-c', 'import sys; assert sys.prefix != sys.base_prefix'], check=True)
    try:
        api.create(python.parent.parent, with_pip=False)
    except FileExistsError:
        pass
    else:
        raise AssertionError('Existing directory reused')
print('Passed')
```

## Source

Adapted from [PyPack · pypack_setup.py line 1499](https://github.com/4Raisan/PyPack/blob/791ba07197c761e2dd9dcdfcb83470dab149586e/pypack_setup.py#L1499) by Rashen Anupama (4Raisan). Inventory T136 · [MIT license](../../LICENSE).
