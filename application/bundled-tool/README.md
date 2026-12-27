<h1><img src="assets/banner.svg" width="100%" alt="Bundled Tool Locator"></h1>

Search expected sidecar locations for a packaged executable.

![Tool name → Bundle roots → Candidates → Result](assets/architecture.svg)

## Use in your project

Copy [bundled_tool.py](bundled_tool.py) into your project. List trusted installation directories in priority order and pass complete executable names including platform suffixes. This locates a bundled file. Verify execution permissions and package integrity before launching it.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import bundled_tool as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as root:
    target = Path(root, 'render.exe')
    target.touch()
    assert api.locate([root], ['render-x64.exe', 'render.exe']) == target.resolve()
    try:
        api.locate([root], ['../render.exe'])
    except ValueError:
        pass
    else:
        raise AssertionError('Unexpected path accepted')
print('Passed')
```

## Source

Adapted from [LearningEdge · src-tauri/src/sidecars.rs line 39](https://github.com/4Raisan/LearningEdge/blob/89acef2d29b4863df41e3a96ee4101c6ef8fbccd/src-tauri/src/sidecars.rs#L39) by Rashen Anupama (4Raisan). Inventory T169 · [MIT license](../../LICENSE).
