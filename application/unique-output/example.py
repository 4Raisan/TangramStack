import unique_output as api

from tempfile import TemporaryDirectory
from pathlib import Path

with TemporaryDirectory() as tmp:
    with api.create(tmp, 'out.txt') as first:
        first.write(b'one')
    with api.create(tmp, 'out.txt') as second:
        assert Path(second.name).name == 'out (2).txt'
    assert Path(tmp, 'out.txt').read_bytes() == b'one'
print('Passed')
