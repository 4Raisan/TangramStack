import paired_input_processing as api

from operator import mul
from unittest.mock import Mock

assert api.process_pairs('2   -4', '3\t5', mul) == [6, -20]
assert api.process_pairs('', '  ', mul) == []
operation = Mock()
for first, second in [('1 2', '3'), ('1 x', '2 3')]:
    try:
        api.process_pairs(first, second, operation)
    except ValueError:
        pass
    else:
        raise AssertionError('Invalid input should fail before applying operation')
operation.assert_not_called()
print('Passed')
