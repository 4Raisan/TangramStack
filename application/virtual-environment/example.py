import virtual_environment as api

from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

with TemporaryDirectory() as tmp:
    python = api.create(Path(tmp, 'env'), with_pip=False)
    subprocess.run([python, '-c', 'import sys; assert sys.prefix != sys.base_prefix'], check=True)
    try:
        api.create(python.parent.parent, with_pip=False)
    except FileExistsError:
        pass
    else:
        raise AssertionError('Existing directory reused')
print('Passed')
