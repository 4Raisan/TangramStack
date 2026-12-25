import dpi_initialization as api

import sys

result = api.enable()
assert isinstance(result, bool)
if sys.platform != 'win32':
    assert not result
print('Passed')
