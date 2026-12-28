import durable_write as api

from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch

with TemporaryDirectory() as root:
    target = Path(root, 'report.txt')
    api.write(target, b'first')
    with patch.object(api.os, 'replace', side_effect=OSError):
        try:
            api.write(target, b'next')
        except OSError:
            pass
    assert target.read_bytes() == b'first'
    assert list(Path(root).iterdir()) == [target]
print('Passed')
