import base64
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile


def _target(root, name):
    part = Path(name)
    if not part.parts or part.anchor or '..' in part.parts or ':' in name:
        raise ValueError('Expected a relative output path')
    path = root / part
    if path.is_symlink() or not path.resolve().is_relative_to(root) or part.parts[0].lower() == '.publish.json':
        raise ValueError('Unsafe output path')
    return path


def _write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    Path(stream.name).replace(path)


def recover(directory):
    root = Path(directory).resolve()
    journal = root / '.publish.json'
    if journal.exists():
        for name, value in json.loads(journal.read_bytes()).items():
            path = _target(root, name)
            if value is None:
                path.unlink(missing_ok=True)
            else:
                _write(path, base64.b64decode(value, validate=True))
        journal.unlink()


def publish(directory, outputs):
    root = Path(directory).resolve()
    recover(root)
    snapshot = {}
    for name in outputs:
        path = _target(root, name)
        snapshot[name] = base64.b64encode(path.read_bytes()).decode() if path.exists() else None
    journal = root / '.publish.json'
    _write(journal, json.dumps(snapshot).encode())
    try:
        for name, data in outputs.items():
            _write(_target(root, name), data)
    except Exception:
        recover(root)
        raise
    journal.unlink()
