<h1><img src="assets/banner.svg" width="100%" alt="Multi-File Publish Recovery"></h1>

Restore a journaled snapshot after an interrupted update before trying the next group of generated files.

![Output set → Save originals → Replace files → Clear journal](assets/architecture.svg)

## Use in your project

Copy [publish_recovery.py](publish_recovery.py) into your project. Use a private directory with a single writer. Call recover at startup after interruption. Readers can see mixed versions during writes. Keep snapshots small and on a local filesystem. This handles process interruption, with no power-loss durability guarantee.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import publish_recovery as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as root:
    api.publish(root, {'a': b'first', 'b': b'second'})
    try:
        api.publish(root, {'a': b'changed', 'b': None})
    except TypeError:
        pass
    assert Path(root, 'a').read_bytes() == b'first'
    assert Path(root, 'b').read_bytes() == b'second'
print('Passed')
```

## Source

Adapted from [4Raisan · scripts/publish_activity.py line 26](https://github.com/4Raisan/4Raisan/blob/dcf7b880785dbbc0a12bacf9ddedc26cfa9c1ab0/scripts/publish_activity.py#L26) by Rashen Anupama (4Raisan). Inventory T203 · [MIT license](../../LICENSE).
