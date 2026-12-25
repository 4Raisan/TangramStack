import process_cancellation as api

import sys

child = api.launch([sys.executable, '-c', 'import time; time.sleep(20)'])
try:
    status = api.cancel(child)
    assert status != 0 and api.cancel(child) == status
finally:
    if child.poll() is None:
        child.kill()
        child.wait()
print('Passed')
