<h1><img src="assets/banner.svg" width="100%" alt="Corrupt Settings Backup"></h1>

Preserve an unreadable configuration separately so recovery can start without losing the original.

![Configuration → Parse → Backup → Recovery](assets/architecture.svg)

## Use in your project

Copy [corrupt_settings.py](corrupt_settings.py) into your project. Call under your settings lock. Returns a pair containing the parsed value or the backup path. Write defaults only after a successful backup. Invalid bytes remain in place until you replace the original. File access errors propagate.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import corrupt_settings as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as tmp:
    path = Path(tmp, 'settings.json')
    path.write_bytes(b'{broken')
    value, backup = api.load_or_backup(path)
    assert value is None and backup.read_bytes() == path.read_bytes()
    assert api.load_or_backup(path)[1] != backup
    path.write_text('{}')
    assert api.load_or_backup(path) == ({}, None)
print('Passed')
```

## Source

Adapted from [Cosplay · internal/config/store.go line 81](https://github.com/4Raisan/Cosplay/blob/52cf7d578a805c4539406e41469fd45444169cdd/internal/config/store.go#L81) by Rashen Anupama (4Raisan). Inventory T138 · [MIT license](../../LICENSE).
