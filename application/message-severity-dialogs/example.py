import message_severity_dialogs as api

from unittest.mock import Mock

parent = object()
dialogs = Mock()
for severity in ('info', 'warning', 'error'):
    api.show_result(parent, severity, 'Save', 'Details', dialogs)
    getattr(dialogs, 'show' + severity).assert_called_once_with('Save', 'Details', parent=parent)
try:
    api.show_result(parent, 'other', 'Save', 'Details', dialogs)
except ValueError:
    pass
else:
    raise AssertionError('Unknown severity should fail')
assert len(dialogs.mock_calls) == 3
print('Passed')
