import atomic_settings as api

from tempfile import TemporaryDirectory
from pathlib import Path
import json

with TemporaryDirectory() as tmp:
    path = Path(tmp, 'settings.json')
    api.save(path, {'size': 12})
    api.save(path, {'size': 16})
    try:
        api.save(path, {'size': float('nan')})
    except ValueError:
        pass
    assert json.loads(path.read_text()) == {'size': 16}
    assert list(path.parent.iterdir()) == [path]
print('Passed')
