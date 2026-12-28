import elapsed_time_display as api

from unittest.mock import Mock

clock = Mock(side_effect=[3.0, 4.234])
action = Mock(return_value={'saved': 2})
assert api.time_action(action, clock) == ({'saved': 2}, '1.23 s')
action.assert_called_once_with()
assert clock.call_count == 2
print('Passed')
