<h1><img src="assets/banner.svg" width="100%" alt="Settings Location Migration"></h1>

Copy recognized legacy settings into a new location without overwriting current preferences.

![Old settings → Recognition → Stage → Publish](assets/architecture.svg)

## Use in your project

Copy [settings_migration.py](settings_migration.py) into your project. Supply trusted paths and keys unique to your app. The original stays available for rollback. Publication uses a hard link on a supporting filesystem and fails if unsupported. Invalid JSON raises before any write.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import settings_migration as api

from tempfile import TemporaryDirectory
from pathlib import Path

with TemporaryDirectory() as root:
    old, new = Path(root, 'old.json'), Path(root, 'state', 'app.json')
    old.write_text('{"theme":"dark"}')
    assert not api.migrate(old, new, ['missing'])
    assert api.migrate(old, new, ['theme'])
    new.write_text('{}')
    assert not api.migrate(old, new, ['theme'])
    assert new.read_text() == '{}' and old.exists()
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/config.py line 69](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/config.py#L69) by Rashen Anupama (4Raisan). Inventory T091 · [MIT license](../../LICENSE).
