from pathlib import Path
from uuid import uuid4
import os
import re
import stat


def storage(root):
    folder = root / '.trash'
    folder.mkdir(exist_ok=True)
    if folder.resolve() != folder:
        raise ValueError('Unexpected trash location')
    return folder


def put(workspace, name):
    root = Path(workspace).resolve(strict=True)
    if not name or Path(name).name != name or name in ('.', '..') or ':' in name:
        raise ValueError('Expected one file name')
    source = root / name
    if not stat.S_ISREG(source.lstat().st_mode):
        raise ValueError('Expected a regular file')
    entry = storage(root) / uuid4().hex
    entry.mkdir()
    source.rename(entry / name)
    return entry.name


def restore(workspace, ticket):
    if not re.fullmatch('[0-9a-f]{32}', ticket):
        raise ValueError('Invalid ticket')
    root = Path(workspace).resolve(strict=True)
    entry = storage(root) / ticket
    if entry.resolve() != entry:
        raise ValueError('Unexpected entry location')
    item, = entry.iterdir()
    if not stat.S_ISREG(item.lstat().st_mode):
        raise ValueError('Invalid payload')
    destination = root / item.name
    os.link(item, destination)
    item.unlink()
    entry.rmdir()
    return destination
