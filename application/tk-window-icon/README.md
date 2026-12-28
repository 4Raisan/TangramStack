<h1><img src="assets/banner.svg" width="100%" alt="Tk Window Icon"></h1>

Set a window icon from an ICO asset.

![App → Resolve → Check → Tk](assets/architecture.svg)

## Use in your project

Copy [tk_window_icon.py](tk_window_icon.py) into your project. Place your ICO under assets beside the module that owns it. Call apply_icon(root, __file__) after creating the Tk window. ICO support for iconbitmap is intended for Windows. The example checks path resolution and the window call using a stand-in object.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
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
```

## Source

Adapted from [Tkinter-GUI-making- · Part-06-(Using Icons, Images, Exit Buttons).py line 8](https://github.com/4Raisan/Tkinter-GUI-making-/blob/a7ab1c10a61299e3d9d2b544eea96cd403685f6f/Part-06-%28Using%20Icons%2C%20Images%2C%20Exit%20Buttons%29.py#L8) by Rashen Anupama (4Raisan). Inventory T230 · [MIT license](../../LICENSE).
