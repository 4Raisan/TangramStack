import publish_recovery as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as root:
    api.publish(root, {'a': b'first', 'b': b'second'})
    try:
        api.publish(root, {'a': b'changed', 'b': None})
    except TypeError:
        pass
    assert Path(root, 'a').read_bytes() == b'first'
    assert Path(root, 'b').read_bytes() == b'second'
print('Passed')
