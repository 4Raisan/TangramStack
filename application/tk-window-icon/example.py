import tk_window_icon as api

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock

with TemporaryDirectory() as folder:
    anchor = Path(folder, 'app.py').resolve()
    icon = anchor.parent / 'assets' / 'app.ico'
    icon.parent.mkdir()
    icon.touch()
    window = Mock()
    assert api.apply_icon(window, anchor) == icon
    window.iconbitmap.assert_called_once_with(str(icon))
    try:
        api.apply_icon(window, anchor, 'missing.ico')
    except FileNotFoundError:
        pass
    else:
        raise AssertionError('Missing icon should fail before applying it')
print('Passed')
