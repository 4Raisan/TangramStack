from pathlib import Path
import math
import stat


def candidates(folder, protected, *, now, retention):
    if not math.isfinite(retention) or retention <= 0 or not math.isfinite(now):
        raise ValueError('Supply a finite time and positive retention period')
    keep = {Path(item).resolve() for item in protected}
    for path in Path(folder).resolve().iterdir():
        if path.suffix.lower() not in {'.part', '.ytdl'} or path in keep:
            continue
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISREG(info.st_mode) and info.st_mtime <= now - retention:
            yield path, info.st_size
