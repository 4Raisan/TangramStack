<h1><img src="assets/banner.svg" width="100%" alt="ZIP Manifest Identity"></h1>

Recognize a previously opened archive by entry names, sizes and CRCs without reading every body.

![ZIP file → Entries → Digest → Cache](assets/architecture.svg)

## Use in your project

Copy [zip_manifest.py](zip_manifest.py) into your project. Pass a path or seekable binary file. Entry order matters. This cache key does not authenticate contents. Use trusted or size-limited archives.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import zip_manifest as api

from io import BytesIO
from zipfile import ZipFile


def key(body):
    stream = BytesIO()
    with ZipFile(stream, 'w') as archive:
        archive.writestr('note.txt', body)
    return api.identity(stream)


assert key('one') == key('one')
assert key('one') != key('two')
print('Passed')
```

## Source

Adapted from Vision · `archive.js` line 6 by Rashen Anupama (4Raisan). Inventory T273 · [MIT license](../../LICENSE).
