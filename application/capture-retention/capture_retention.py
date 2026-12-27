from pathlib import Path
from stat import S_ISREG


def plan(directory, claims, cutoff, budget):
    if budget < 0:
        raise ValueError('Negative storage budget')
    owned = []
    total = 0
    for name, keep in claims.items():
        if not name or name in ('.', '..') or Path(name).name != name:
            raise ValueError('Expected a direct child')
        path = Path(directory) / name
        try:
            info = path.lstat()
        except FileNotFoundError:
            continue
        if S_ISREG(info.st_mode):
            total += info.st_size
            if not keep:
                owned.append((info.st_mtime, name, info.st_size))
    remove = []
    for modified, name, size in sorted(owned):
        if modified < cutoff or total > budget:
            remove.append(name)
            total -= size
    return remove, total
