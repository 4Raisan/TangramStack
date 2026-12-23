<h1><img src="assets/banner.svg" width="100%" alt="HTTP Byte-Range Reader"></h1>

Fetch a limited region of a remote file so a parser can inspect it without a full download.

![File URL → Inclusive offsets → Validate response → Return bytes](assets/architecture.svg)

## Use in your project

Copy [byte_range.py](byte_range.py) into your project. Supply a trusted HTTPS URL, known file size and inclusive offsets. The server must provide a matching Content-Range and uncompressed bytes. Inject an opener for a custom HTTP session. The offline example simulates a partial response and a server ignoring the range.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import byte_range as api

from io import BytesIO

def serve(request, timeout):
    assert request.get_header('Range') == 'bytes=2-4'
    response = BytesIO(b'cde')
    response.status = status
    response.headers = {'Content-Range': 'bytes 2-4/8'}
    return response

status = 206
url = 'https://example.org/file'
assert api.read_range(url, 8, 2, 4, opener=serve) == b'cde'
status = 200
try:
    api.read_range(url, 8, 2, 4, opener=serve)
except ValueError as error:
    assert 'range' in str(error)
else:
    raise AssertionError('Full response accepted')
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/split.py line 68](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/split.py#L68) by Rashen Anupama (4Raisan). Inventory T089 · [MIT license](../../LICENSE).
