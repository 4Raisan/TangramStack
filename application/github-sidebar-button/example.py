import github_sidebar_button as api

from unittest.mock import Mock

opened = []
factory = Mock()
api.sidebar_button(None, 'example', 'demo', opener=opened.append, factory=factory)
assert not opened
factory.call_args.kwargs['command']()
assert opened == ['https://github.com/example/demo']
try:
    api.sidebar_button(None, 'example', '../other', factory=factory)
except ValueError:
    pass
else:
    raise AssertionError('Invalid repository accepted')
print('Passed')
