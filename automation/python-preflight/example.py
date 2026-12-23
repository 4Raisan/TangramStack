import python_preflight as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as root:
    Path(root, 'EXTERNALLY-MANAGED').touch()
    assert api.preflight(stdlib=root, packages=root, isolated=False) == 'managed'
    assert api.preflight(stdlib=root, packages=root, isolated=True) == 'writable'
print('Passed')
