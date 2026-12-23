import activity_log as api

from tempfile import TemporaryDirectory
from pathlib import Path

with TemporaryDirectory() as tmp:
    log = Path(tmp) / 'activity.log'
    api.record(log, 'old')
    last = api.record(log, 'two\nlines', lines=1)
    assert log.read_text().splitlines() == [last]
    assert last.endswith('two lines')
print('Passed')
