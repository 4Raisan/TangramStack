import minimum_value_stepper as api

from unittest.mock import Mock

display = Mock()
minus, plus = api.connect_stepper(display, initial=2, minimum=1)
assert [minus(), minus(), plus(), plus(), minus()] == [1, 1, 2, 3, 2]
assert [entry.args[0] for entry in display.set.call_args_list] == [2, 1, 1, 2, 3, 2]
print('Passed')
