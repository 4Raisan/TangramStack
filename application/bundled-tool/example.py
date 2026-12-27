import bundled_tool as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as root:
    target = Path(root, 'render.exe')
    target.touch()
    assert api.locate([root], ['render-x64.exe', 'render.exe']) == target.resolve()
    try:
        api.locate([root], ['../render.exe'])
    except ValueError:
        pass
    else:
        raise AssertionError('Unexpected path accepted')
print('Passed')
