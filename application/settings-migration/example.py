import settings_migration as api

from tempfile import TemporaryDirectory
from pathlib import Path

with TemporaryDirectory() as root:
    old, new = Path(root, 'old.json'), Path(root, 'state', 'app.json')
    old.write_text('{"theme":"dark"}')
    assert not api.migrate(old, new, ['missing'])
    assert api.migrate(old, new, ['theme'])
    new.write_text('{}')
    assert not api.migrate(old, new, ['theme'])
    assert new.read_text() == '{}' and old.exists()
print('Passed')
