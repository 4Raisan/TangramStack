import conditional_update_button as api

from unittest.mock import Mock

button = Mock()
for state in api.ReleaseState:
    api.render(button, state)
button.pack.assert_called_once_with(fill='x', pady=2)
assert button.pack_forget.call_count == 3
print('Passed')
