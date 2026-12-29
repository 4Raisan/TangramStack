from hashlib import sha256
from json import dumps
from zipfile import ZipFile


def identity(source):
    digest = sha256()
    with ZipFile(source) as archive:
        for item in archive.infolist():
            row = [item.filename, item.CRC, item.file_size]
            digest.update(dumps(row, ensure_ascii=True).encode('ascii'))
    return digest.hexdigest()
