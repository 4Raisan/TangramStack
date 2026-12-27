<h1><img src="assets/banner.svg" width="100%" alt="Capture Retention Ledger"></h1>

Reconcile the manifest against owned captures before applying retention rules and preserve manually kept files.

![Manifest → Inspect → Retention → Plan](assets/architecture.svg)

## Use in your project

Copy [capture_retention.py](capture_retention.py) into your project. Pass a trusted directory and a mapping from simple filenames to keep flags. Kept files count toward the byte budget. This produces a review list only. Recheck ownership and active jobs under a lock before acting.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import capture_retention as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as root:
    for name in ('saved', 'old', 'unmanaged'):
        Path(root, name).write_bytes(b'abc')
    assert api.plan(root, {'saved': True, 'old': False}, 0, 2) == (['old'], 3)
    assert Path(root, 'old').exists()
print('Passed')
```

## Source

Adapted from [J.E.A.N. · crates/jean-core/src/captures.rs line 435](https://github.com/4Raisan/J.E.A.N./blob/3b34089c83e70cae16f4f1997b3d69f73fbb18b0/crates/jean-core/src/captures.rs#L435) by Rashen Anupama (4Raisan). Inventory T155 · [MIT license](../../LICENSE).
