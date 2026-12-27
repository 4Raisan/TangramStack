<h1><img src="assets/banner.svg" width="100%" alt="Recoverable Workspace Trash"></h1>

Move a workspace item into managed storage with a restore path.

![Workspace → Trash entry → Move → Restore](assets/architecture.svg)

## Use in your project

Copy [workspace_trash.py](workspace_trash.py) into your project. Use a trusted, single-writer workspace on a filesystem supporting hard links. Only regular files directly under the root are accepted. Keep the returned ticket. The entry folder preserves the filename across restarts. An interrupted restore can leave both copies.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import workspace_trash as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as root:
    file = Path(root, 'draft.txt')
    file.write_text('original')
    ticket = api.put(root, file.name)
    file.write_text('new')
    try:
        api.restore(root, ticket)
    except FileExistsError:
        assert file.read_text() == 'new'
    else:
        raise AssertionError('Overwrote the replacement')
    file.rename(Path(root, 'other.txt'))
    assert api.restore(root, ticket).read_text() == 'original'
    try:
        api.put(root, '../draft.txt')
    except ValueError:
        pass
    else:
        raise AssertionError('Accepted a parent path')
print('Passed')
```

## Source

Adapted from [J.E.A.N. · tools/jean-desktop/workspace_trash.py line 124](https://github.com/4Raisan/J.E.A.N./blob/3b34089c83e70cae16f4f1997b3d69f73fbb18b0/tools/jean-desktop/workspace_trash.py#L124) by Rashen Anupama (4Raisan). Inventory T156 · [MIT license](../../LICENSE).
