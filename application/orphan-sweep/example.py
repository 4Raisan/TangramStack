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
