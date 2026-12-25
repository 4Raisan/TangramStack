<h1><img src="assets/banner.svg" width="100%" alt="Windows DPI Initialization"></h1>

Request DPI awareness before building the Tk interface to improve scaling on high-density screens.

![Startup → Platform → System DPI → Fallback](assets/architecture.svg)

## Use in your project

Copy [dpi_initialization.py](dpi_initialization.py) into your project. Call once before creating Tk or any native windows. Prefer your application manifest when you control packaging. This requests system DPI awareness. A false result can mean that a manifest already selected a mode.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import dpi_initialization as api

import sys

result = api.enable()
assert isinstance(result, bool)
if sys.platform != 'win32':
    assert not result
print('Passed')
```

## Source

Adapted from [PyPack · pypack_setup.py line 1031](https://github.com/4Raisan/PyPack/blob/791ba07197c761e2dd9dcdfcb83470dab149586e/pypack_setup.py#L1031) by Rashen Anupama (4Raisan). Inventory T134 · [MIT license](../../LICENSE).
