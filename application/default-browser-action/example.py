import default_browser_action as api

from unittest.mock import Mock

opener = Mock(return_value=True)
url = 'https://docs.example.test/guide'
show = api.help_action(url, {'docs.example.test'}, opener)
opener.assert_not_called()
assert show() is True
opener.assert_called_once_with(url, new=2)
for wrong in ['http://docs.example.test', 'https://docs.example.test@other.test',
              'https://docs.example.test:99/', 'https://other.test']:
    try:
        api.help_action(wrong, {'docs.example.test'}, opener)
    except ValueError:
        pass
    else:
        raise AssertionError('Disallowed URL accepted')
assert opener.call_count == 1
print('Passed')
