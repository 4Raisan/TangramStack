<h1><img src="assets/banner.svg" width="100%" alt="Durable Single-File Write"></h1>

Flush and sync a temporary file in the target folder before replacing the destination.

![Target → Content → Disk → Publish](assets/architecture.svg)

## Use in your project

Copy [durable_write.py](durable_write.py) into your project. Pass bytes and an existing trusted parent directory. The replacement takes the temporary file permissions. Coordinate concurrent writers externally. Parent directory syncing is available on POSIX filesystems that support it.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import durable_write as api

from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch

with TemporaryDirectory() as root:
    target = Path(root, 'report.txt')
    api.write(target, b'first')
    with patch.object(api.os, 'replace', side_effect=OSError):
        try:
            api.write(target, b'next')
        except OSError:
            pass
    assert target.read_bytes() == b'first'
    assert list(Path(root).iterdir()) == [target]
print('Passed')
```

## Source

Adapted from [4Raisan · scripts/publish_activity.py line 14](https://github.com/4Raisan/4Raisan/blob/dcf7b880785dbbc0a12bacf9ddedc26cfa9c1ab0/scripts/publish_activity.py#L14) by Rashen Anupama (4Raisan). Inventory T202 · [MIT license](../../LICENSE).
