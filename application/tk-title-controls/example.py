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
