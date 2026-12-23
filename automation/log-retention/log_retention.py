from pathlib import Path
from stat import S_ISREG
from time import time


def plan(directory, prefix, *, days=30, keep=100, now=None):
    if not prefix or any(type(n) is not int or n < 0 for n in (days, keep)):
        raise ValueError('Provide a prefix and nonnegative integer limits')
    now = time() if now is None else now
    expired, recent = [], []
    for path in Path(directory).iterdir():
        if not path.name.startswith(prefix) or path.suffix != '.log':
            continue
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        if not S_ISREG(info.st_mode) or info.st_mtime > now:
            continue
        if days and now - info.st_mtime > days * 86400:
            expired.append(path)
        else:
            recent.append((info.st_mtime, path))
    recent.sort(reverse=True)
    if keep:
        expired.extend(path for _, path in recent[keep:])
    return sorted(expired)
