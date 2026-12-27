from pathlib import Path


def locate(roots, names):
    candidates = tuple(names)
    for name in candidates:
        if not name or Path(name).name != name or name in ('.', '..') or ':' in name:
            raise ValueError('Expected a filename')
    for directory in roots:
        root = Path(directory).resolve()
        for name in candidates:
            candidate = (root / name).resolve()
            if candidate.parent == root and candidate.is_file():
                return candidate
    raise FileNotFoundError('Bundled tool unavailable')
