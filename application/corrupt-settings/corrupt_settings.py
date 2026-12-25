from pathlib import Path
from datetime import datetime, timezone
import json
import os
import tempfile


def load_or_backup(path):
    target = Path(path)
    raw = target.read_bytes()
    try:
        return json.loads(raw.decode('utf-8-sig')), None
    except (ValueError, UnicodeError):
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False,
                                         prefix=f'{target.name}.corrupt.{stamp}.',
                                         suffix='.bak') as copy:
            copy.write(raw)
            copy.flush()
            os.fsync(copy.fileno())
        return None, Path(copy.name)
