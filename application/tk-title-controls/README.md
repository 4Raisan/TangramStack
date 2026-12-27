<h1><img src="assets/banner.svg" width="100%" alt="Tk Title Bar Controls"></h1>

Wire close, minimize and tray buttons to separate handlers and keep the surrounding header draggable.

![Header → Buttons → Callbacks → Text](assets/architecture.svg)

## Use in your project

Copy [tk_title_controls.py](tk_title_controls.py) into your project. Mount once in an existing Tk header frame and supply the three action callbacks and a drag binder. Pass the existing noninteractive header widgets in drag_widgets. The example checks callbacks and drag targets with a button double. Window decorations and OS tray creation belong to the host.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import tk_title_controls as api

class Button:
    def __init__(self, parent, **options):
        self.parent, self.options = parent, options

    def pack(self, **options):
        self.packing = options

    def invoke(self):
        self.options['command']()


actions, draggable = [], []
header, label = object(), object()
buttons = api.add_title_controls(
    header, close=lambda: actions.append('close'), minimize=lambda: actions.append('min'),
    tray=lambda: actions.append('tray'), bind_drag=draggable.append,
    drag_widgets=(label,), button_factory=Button,
)
for button in buttons:
    assert button.parent is header and button.packing['side'] == 'right'
    button.invoke()
assert actions == ['close', 'min', 'tray']
assert draggable == [header, label]
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/shell.py line 83](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/shell.py#L83) by Rashen Anupama (4Raisan). Inventory T187 · [MIT license](../../LICENSE).
