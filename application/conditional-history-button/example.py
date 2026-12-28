import conditional_history_button as api

from unittest.mock import Mock

button = Mock()
options = {}
button.configure.side_effect = lambda **changes: options.update(changes)
ready = False
action = Mock(return_value='history')
refresh = api.connect_history(button, lambda: ready, action)
assert options['state'] == 'disabled'
ready = True
refresh()
assert options['state'] == 'normal' and options['command']() == 'history'
ready = False
assert options['command']() is None and options['state'] == 'disabled'
action.assert_called_once_with()
print('Passed')
