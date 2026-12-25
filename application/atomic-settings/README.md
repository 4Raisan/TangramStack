<h1><img src="assets/banner.svg" width="100%" alt="Atomic JSON Settings"></h1>

Write JSON through temporary storage before replacing the active configuration.

![Settings → Sibling file → Flush → Replace](assets/architecture.svg)

## Use in your project

Copy [atomic_settings.py](atomic_settings.py) into your project. Use a trusted local directory. Readers see the old or new complete file on filesystems with atomic replace. Concurrent writers need external coordination. The parent directory itself is not synced.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import atomic_settings as api

from tempfile import TemporaryDirectory
from pathlib import Path
import json

with TemporaryDirectory() as tmp:
    path = Path(tmp, 'settings.json')
    api.save(path, {'size': 12})
    api.save(path, {'size': 16})
    try:
        api.save(path, {'size': float('nan')})
    except ValueError:
        pass
    assert json.loads(path.read_text()) == {'size': 16}
    assert list(path.parent.iterdir()) == [path]
print('Passed')
```

## Source

Adapted from [Cosplay · internal/config/store.go line 34](https://github.com/4Raisan/Cosplay/blob/52cf7d578a805c4539406e41469fd45444169cdd/internal/config/store.go#L34) by Rashen Anupama (4Raisan). Inventory T137 · [MIT license](../../LICENSE).
