import corrupt_settings as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as tmp:
    path = Path(tmp, 'settings.json')
    path.write_bytes(b'{broken')
    value, backup = api.load_or_backup(path)
    assert value is None and backup.read_bytes() == path.read_bytes()
    assert api.load_or_backup(path)[1] != backup
    path.write_text('{}')
    assert api.load_or_backup(path) == ({}, None)
print('Passed')
