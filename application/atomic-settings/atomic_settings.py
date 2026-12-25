import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile


def save(path, settings):
    body = json.dumps(settings, ensure_ascii=False, indent=2, allow_nan=False) + '\n'
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    stream = NamedTemporaryFile(mode='w', dir=target.parent, encoding='utf-8', delete=False)
    try:
        with stream:
            stream.write(body)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(stream.name, target)
    finally:
        Path(stream.name).unlink(missing_ok=True)
