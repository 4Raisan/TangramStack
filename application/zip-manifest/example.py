import zip_manifest as api

from io import BytesIO
from zipfile import ZipFile


def key(body):
    stream = BytesIO()
    with ZipFile(stream, 'w') as archive:
        archive.writestr('note.txt', body)
    return api.identity(stream)


assert key('one') == key('one')
assert key('one') != key('two')
print('Passed')
