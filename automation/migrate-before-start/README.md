<h1><img src="assets/banner.svg" width="100%" alt="Migrate Before Startup"></h1>

Start a service only after the migration command succeeds.

![Launch command → Run migration → Check exit code → Start service](assets/architecture.svg)

## Use in your project

Copy [migrate_before_start.py](migrate_before_start.py) into your project. Use argument lists for trusted executables. Run one migration leader if your database cannot serialize concurrent deploys. A successful migration replaces the launcher with the server process.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import migrate_before_start as api

from subprocess import CalledProcessError
from unittest.mock import Mock

start = Mock()
api.launch(['migrate'], ['server', '--prod'], run=Mock(), replace=start)
start.assert_called_once_with('server', ['server', '--prod'])
try:
    api.launch(['migrate'], ['server'], run=Mock(side_effect=CalledProcessError(1, 'migrate')), replace=start)
except CalledProcessError:
    pass
assert start.call_count == 1
print('Passed')
```

## Source

Adapted from [Luxora · backend/package.json line 8](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/package.json#L8) by Rashen Anupama (4Raisan). Inventory T015 · [MIT license](../../LICENSE).
