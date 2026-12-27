import workspace_trash as api

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as root:
    file = Path(root, 'draft.txt')
    file.write_text('original')
    ticket = api.put(root, file.name)
    file.write_text('new')
    try:
        api.restore(root, ticket)
    except FileExistsError:
        assert file.read_text() == 'new'
    else:
        raise AssertionError('Overwrote the replacement')
    file.rename(Path(root, 'other.txt'))
    assert api.restore(root, ticket).read_text() == 'original'
    try:
        api.put(root, '../draft.txt')
    except ValueError:
        pass
    else:
        raise AssertionError('Accepted a parent path')
print('Passed')
