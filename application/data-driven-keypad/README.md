<h1><img src="assets/banner.svg" width="100%" alt="Data-Driven Keypad"></h1>

Build button labels and grid coordinates from a small table so layouts can change independently of actions.

![Layout → Factory → Grid → Dispatch](assets/architecture.svg)

## Use in your project

Copy [data_driven_keypad.py](data_driven_keypad.py) into your project. Pass a Tk container and rows of labels. Use None for an empty position. The same callback receives each label, so route action keys in the host. Use a dedicated container or reserve the matching grid cells.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import data_driven_keypad as api

from unittest.mock import Mock

root = object()
events = []
cells = []

def factory(parent, text, command):
    assert parent is root
    button = Mock()
    cells.append((text, command))
    return button

a, b, c = api.build_keypad(root, [['1', None, '3'], ['Clear']], events.append, factory)
assert [label for label, _ in cells] == ['1', '3', 'Clear']
a.grid.assert_called_once_with(row=0, column=0, sticky='nsew')
b.grid.assert_called_once_with(row=0, column=2, sticky='nsew')
c.grid.assert_called_once_with(row=1, column=0, sticky='nsew')
for _, click in cells:
    click()
assert events == ['1', '3', 'Clear']
print('Passed')
```

## Source

Adapted from [tkinter_Calculator_project01.py · tkinter-Calculator.py line 61](https://github.com/4Raisan/tkinter_Calculator_project01.py/blob/04435646fee8f4c8464bcb9935f3ffe1a32caaad/tkinter-Calculator.py#L61) by Rashen Anupama (4Raisan). Inventory T233 · [MIT license](../../LICENSE).
