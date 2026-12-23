<h1><img src="assets/banner.svg" width="100%" alt="Log Retention Planner"></h1>

Select old logs by age and count before deleting anything.

![Log directory → Age cutoff → Count limit → Prune plan](assets/architecture.svg)

## Use in your project

Copy [log_retention.py](log_retention.py) into your project. Use a dedicated folder and an application-specific prefix. The function lists matching .log files to review. Zero disables the corresponding limit. Recheck file identity before any deletion in the host application.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import log_retention as api

from pathlib import Path
from tempfile import TemporaryDirectory
import os

with TemporaryDirectory() as folder:
    for name, stamp in [('app-old', 1), ('app-a', 99998), ('app-b', 99999),
                        ('app-future', 100001), ('other', 1)]:
        file = Path(folder, name + '.log')
        file.touch()
        os.utime(file, (stamp, stamp))
    paths = api.plan(folder, 'app-', days=1, keep=1, now=100000)
    assert [p.name for p in paths] == ['app-a.log', 'app-old.log']
    assert all(p.exists() for p in paths)
print('Passed')
```

## Source

Adapted from [J.E.A.N. · crates/jean-core/src/logging.rs line 165](https://github.com/4Raisan/J.E.A.N./blob/3b34089c83e70cae16f4f1997b3d69f73fbb18b0/crates/jean-core/src/logging.rs#L165) by Rashen Anupama (4Raisan). Inventory T154 · [MIT license](../../LICENSE).
