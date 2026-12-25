import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile


def migrate(old, new, required):
    src, dst = Path(old), Path(new)
    if dst.exists() or not src.is_file():
        return False
    value = json.loads(src.read_text(encoding='utf-8'))
    if not required or not isinstance(value, dict) or not set(required) <= value.keys():
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=dst.parent, delete=False) as temp:
        staged = Path(temp.name)
    try:
        staged.write_text(json.dumps(value, indent=2), encoding='utf-8')
        os.link(staged, dst)
        return True
    except FileExistsError:
        return False
    finally:
        staged.unlink(missing_ok=True)
