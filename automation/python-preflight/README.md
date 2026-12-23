<h1><img src="assets/banner.svg" width="100%" alt="Python Environment Preflight"></h1>

Detect OS-managed Python installations and read-only package directories.

![Interpreter → Managed marker → Write access → Install advice](assets/architecture.svg)

## Use in your project

Copy [python_preflight.py](python_preflight.py) into your project. Call before offering package installation. Filesystem permissions can change after a check. Handle installer errors and offer a project virtual environment on failure.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import python_preflight as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as root:
    Path(root, 'EXTERNALLY-MANAGED').touch()
    assert api.preflight(stdlib=root, packages=root, isolated=False) == 'managed'
    assert api.preflight(stdlib=root, packages=root, isolated=True) == 'writable'
print('Passed')
```

## Source

Adapted from [PyPack · pypack_setup.py line 264](https://github.com/4Raisan/PyPack/blob/791ba07197c761e2dd9dcdfcb83470dab149586e/pypack_setup.py#L264) by Rashen Anupama (4Raisan). Inventory T128 · [MIT license](../../LICENSE).
