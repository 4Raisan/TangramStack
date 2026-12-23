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
