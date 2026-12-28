import os
from pathlib import Path
from tempfile import NamedTemporaryFile


def write(path, content):
    target = Path(path)
    temp = NamedTemporaryFile(dir=target.parent, delete=False)
    try:
        with temp:
            temp.write(content)
            temp.flush()
            os.fsync(temp.fileno())
        os.replace(temp.name, target)
        if os.name == 'posix':
            folder = os.open(target.parent, os.O_RDONLY)
            try:
                os.fsync(folder)
            finally:
                os.close(folder)
    finally:
        Path(temp.name).unlink(missing_ok=True)
