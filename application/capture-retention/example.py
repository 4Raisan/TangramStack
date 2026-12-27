import capture_retention as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as root:
    for name in ('saved', 'old', 'unmanaged'):
        Path(root, name).write_bytes(b'abc')
    assert api.plan(root, {'saved': True, 'old': False}, 0, 2) == (['old'], 3)
    assert Path(root, 'old').exists()
print('Passed')
