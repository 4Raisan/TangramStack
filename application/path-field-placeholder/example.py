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
