from pathlib import Path


def create(directory, name, attempts=1000):
    if not name or name in ('.', '..') or any(c in name for c in '/\\:'):
        raise ValueError('Expected a filename')
    path = Path(directory) / name
    for index in range(1, attempts + 1):
        target = path if index == 1 else path.with_name(f'{path.stem} ({index}){path.suffix}')
        try:
            return target.open('xb')
        except FileExistsError:
            continue
    raise FileExistsError('Name attempts exhausted')
