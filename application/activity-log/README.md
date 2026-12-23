<h1><img src="assets/banner.svg" width="100%" alt="Bounded Activity Log"></h1>

Store a bounded history of timestamped messages and notify the UI after writing.

![UI event → Clean text → Retain tail → Notify view](assets/architecture.svg)

## Use in your project

Copy [activity_log.py](activity_log.py) into your project. Use one writer per log. Every append rewrites a small history atomically. The line and character caps bound retained text. Filter sensitive values before calling.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import activity_log as api

from tempfile import TemporaryDirectory
from pathlib import Path

with TemporaryDirectory() as tmp:
    log = Path(tmp) / 'activity.log'
    api.record(log, 'old')
    last = api.record(log, 'two\nlines', lines=1)
    assert log.read_text().splitlines() == [last]
    assert last.endswith('two lines')
print('Passed')
```

## Source

Adapted from [Hannah · src/ActivityLog.cs line 44](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/ActivityLog.cs#L44) by Rashen Anupama (4Raisan). Inventory T073 · [MIT license](../../LICENSE).
