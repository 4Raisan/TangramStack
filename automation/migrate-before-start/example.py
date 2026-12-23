import migrate_before_start as api

from subprocess import CalledProcessError
from unittest.mock import Mock

start = Mock()
api.launch(['migrate'], ['server', '--prod'], run=Mock(), replace=start)
start.assert_called_once_with('server', ['server', '--prod'])
try:
    api.launch(['migrate'], ['server'], run=Mock(side_effect=CalledProcessError(1, 'migrate')), replace=start)
except CalledProcessError:
    pass
assert start.call_count == 1
print('Passed')
