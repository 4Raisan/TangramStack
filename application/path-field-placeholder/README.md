<h1><img src="assets/banner.svg" width="100%" alt="Path Field Placeholder"></h1>

Restore a hint on blur.

![Entry → Focus → Blur → Read](assets/architecture.svg)

## Use in your project

Copy [path_field_placeholder.py](path_field_placeholder.py) into your project. Attach Placeholder to a normal tkinter.Entry, then call its value method when saving or validating the path. Preserve a separate visible label for accessibility. Use this with fields controlled by user entry and focus events. Initialize existing values before attaching.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import path_field_placeholder as api

from types import SimpleNamespace
from unittest.mock import Mock

state = SimpleNamespace(text='', callbacks={})
entry = Mock()
entry.cget.return_value = 'black'
entry.get.side_effect = lambda: state.text
entry.insert.side_effect = lambda _, text: setattr(state, 'text', text)
entry.delete.side_effect = lambda *_: setattr(state, 'text', '')
entry.bind.side_effect = lambda name, fn, **_: state.callbacks.update({name: fn})
field = api.Placeholder(entry, 'Choose a folder')
assert state.text == 'Choose a folder' and field.value() == ''
state.callbacks['<FocusIn>'](None)
assert state.text == ''
entry.insert(0, 'Choose a folder')
state.callbacks['<FocusOut>'](None)
state.callbacks['<FocusIn>'](None)
assert field.value() == 'Choose a folder'
entry.delete(0, 'end')
state.callbacks['<FocusOut>'](None)
assert field.value() == '' and state.text == 'Choose a folder'
print('Passed')
```

## Source

Adapted from [Git-Mate · Git-Mate.py line 94](https://github.com/4Raisan/Git-Mate/blob/abcc4df2a14f28e660b5695f9d66ed55118ba24e/Git-Mate.py#L94) by Rashen Anupama (4Raisan). Inventory T226 · [MIT license](../../LICENSE).
