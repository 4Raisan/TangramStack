import download_history as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as root:
    file = Path(root, 'clip.mp4')
    file.touch()
    rows = [dict(url='clip', variant='720p', path=file.name)]
    assert api.completed(rows, root, 'clip', '720p') == file.resolve()
    assert api.completed(rows, root, 'clip', '1080p') is None
    file.unlink()
    assert api.completed(rows, root, 'clip', '720p') is None
print('Passed')
