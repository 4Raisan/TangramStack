<h1><img src="assets/banner.svg" width="100%" alt="Tk GitHub Sidebar Button"></h1>

Open the configured repository in the default browser from a star button above the version label.

![Configuration → Tk sidebar → Click → Browser](assets/architecture.svg)

## Use in your project

Copy [github_sidebar_button.py](github_sidebar_button.py) into your project. Create the button before packing the version label. The click opens a public GitHub repository URL. The visitor chooses whether to star it. Requires Tkinter. The example records the URL locally.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import github_sidebar_button as api

from unittest.mock import Mock

opened = []
factory = Mock()
api.sidebar_button(None, 'example', 'demo', opener=opened.append, factory=factory)
assert not opened
factory.call_args.kwargs['command']()
assert opened == ['https://github.com/example/demo']
try:
    api.sidebar_button(None, 'example', '../other', factory=factory)
except ValueError:
    pass
else:
    raise AssertionError('Invalid repository accepted')
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/shell.py line 157](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/shell.py#L157) by Rashen Anupama (4Raisan). Inventory T190 · [MIT license](../../LICENSE).
