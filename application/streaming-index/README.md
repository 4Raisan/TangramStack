<h1><img src="assets/banner.svg" width="100%" alt="Streaming Package Index"></h1>

Read package names incrementally from a Simple API HTML index without loading the entire page.

![Index response → UTF-8 decoder → Anchor parser → Consumer](assets/architecture.svg)

## Use in your project

Copy [streaming_index.py](streaming_index.py) into your project. Pass a binary stream such as a trusted package index response negotiated as text/html. Set network timeouts and decompression limits in your HTTP client. The parser expects plain anchor labels. The byte budget limits total input.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import streaming_index as api

from io import BytesIO

data = '<p>é</p><a href="/a/">alpha</a><a>beta-2</a>'.encode()
assert list(api.projects(BytesIO(data), chunk=1)) == ['alpha', 'beta-2']
try:
    list(api.projects(BytesIO(data), budget=8))
except ValueError:
    pass
else:
    raise AssertionError('Expected byte limit')
print('Passed')
```

## Source

Adapted from [PyPack · pypack_setup.py line 508](https://github.com/4Raisan/PyPack/blob/791ba07197c761e2dd9dcdfcb83470dab149586e/pypack_setup.py#L508) by Rashen Anupama (4Raisan). Inventory T131 · [MIT license](../../LICENSE).
