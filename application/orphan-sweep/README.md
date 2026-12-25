<h1><img src="assets/banner.svg" width="100%" alt="Orphan File Sweep"></h1>

Identify leftovers from interrupted work in managed download directories.

![Managed folder → Retention → Exclusions → Review](assets/architecture.svg)

## Use in your project

Copy [orphan_sweep.py](orphan_sweep.py) into your project. Provide absolute paths for transfers that can resume and a retention period in seconds. The iterator never deletes files. Before removal, acquire the queue lock and recheck candidates against current jobs.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import orphan_sweep as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    old, active, final = [Path(folder, n) for n in ('a.part', 'b.ytdl', 'c.mp4')]
    for path in (old, active, final):
        path.touch()
    now = old.stat().st_mtime + 3600
    assert list(api.candidates(folder, [active], now=now, retention=600)) == [(old.resolve(), 0)]
    assert old.exists()
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/engine.py line 678](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/engine.py#L678) by Rashen Anupama (4Raisan). Inventory T088 · [MIT license](../../LICENSE).
