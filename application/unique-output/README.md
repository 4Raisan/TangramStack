<h1><img src="assets/banner.svg" width="100%" alt="Collision-Free Output"></h1>

Choose a free filename when an earlier download already uses the requested name.

![Target path → Exclusive open → Retry suffix → Writable file](assets/architecture.svg)

## Use in your project

Copy [unique_output.py](unique_output.py) into your project. Use a trusted directory and a legal basename. Exclusive creation reserves the name even with concurrent writers. The caller owns partial files after a failed write.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import unique_output as api

from tempfile import TemporaryDirectory
from pathlib import Path

with TemporaryDirectory() as tmp:
    with api.create(tmp, 'out.txt') as first:
        first.write(b'one')
    with api.create(tmp, 'out.txt') as second:
        assert Path(second.name).name == 'out (2).txt'
    assert Path(tmp, 'out.txt').read_bytes() == b'one'
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/naming.py line 75](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/naming.py#L75) by Rashen Anupama (4Raisan). Inventory T084 · [MIT license](../../LICENSE).
