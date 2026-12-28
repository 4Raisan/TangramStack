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
