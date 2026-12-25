import tk_event_pump as api

from queue import Queue
from unittest.mock import Mock

root, queue, results = Mock(), Queue(), []
queue.put(lambda: 1 / 0)
queue.put(lambda: results.append('ready'))
stop = api.start(root, queue, lambda exc: results.append(type(exc)))
root.after.call_args.args[1]()
assert results == [ZeroDivisionError, 'ready']
stop()
root.after_cancel.assert_called_once()
print('Passed')
