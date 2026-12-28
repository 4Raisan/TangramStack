<h1><img src="assets/banner.svg" width="100%" alt="Message Severity Dialogs"></h1>

Choose native information, warning or error dialogs according to the action result.

![Result → Select → Parent → Display](assets/architecture.svg)

## Use in your project

Copy [message_severity_dialogs.py](message_severity_dialogs.py) into your project. Call show_result with a Tk parent on the UI thread. Pass info, warning or error based on your operation result. Tk dialogs are modal. The offline example intercepts the selected calls without displaying native windows.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import message_severity_dialogs as api

from unittest.mock import Mock

parent = object()
dialogs = Mock()
for severity in ('info', 'warning', 'error'):
    api.show_result(parent, severity, 'Save', 'Details', dialogs)
    getattr(dialogs, 'show' + severity).assert_called_once_with('Save', 'Details', parent=parent)
try:
    api.show_result(parent, 'other', 'Save', 'Details', dialogs)
except ValueError:
    pass
else:
    raise AssertionError('Unknown severity should fail')
assert len(dialogs.mock_calls) == 3
print('Passed')
```

## Source

Adapted from [Tkinter-GUI-making- · Part-08-(Popup-Messagebox).py line 9](https://github.com/4Raisan/Tkinter-GUI-making-/blob/a7ab1c10a61299e3d9d2b544eea96cd403685f6f/Part-08-%28Popup-Messagebox%29.py#L9) by Rashen Anupama (4Raisan). Inventory T231 · [MIT license](../../LICENSE).
