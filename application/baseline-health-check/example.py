import baseline_health_check as api

from unittest.mock import Mock

settings = {'id': 'office', 'servers': ['192.0.2.1']}
read = Mock(return_value=settings)
try:
    api.baseline('office', lambda key: False, read)
except OSError:
    read.assert_not_called()
else:
    raise AssertionError('Unhealthy adapter accepted')

def healthy(key):
    return key == 'office'

saved = api.baseline('office', healthy, read)
settings['servers'][0] = '192.0.2.2'
assert saved['servers'] == ['192.0.2.1']
assert api.baseline('office', healthy, read, original=saved) == saved
try:
    api.baseline('guest', healthy, read, original=saved)
except ValueError:
    pass
else:
    raise AssertionError('Cross-adapter rollback accepted')
print('Passed')
