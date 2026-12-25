<h1><img src="assets/banner.svg" width="100%" alt="Download History Lookup"></h1>

Look up an item with its stream selection before repeating a completed transfer.

![Request → Archive → Output → Result](assets/architecture.svg)

## Use in your project

Copy [download_history.py](download_history.py) into your project. Store output paths relative to the selected download folder. Pass records in chronological order. A match confirms file presence only. Use a digest when content integrity matters.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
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
```

## Source

Adapted from [YT-Duo · src/ytduo/engine.py line 857](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/engine.py#L857) by Rashen Anupama (4Raisan). Inventory T087 · [MIT license](../../LICENSE).
