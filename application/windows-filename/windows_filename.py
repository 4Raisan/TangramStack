import re

DEVICES = re.compile(r'^(?:CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])$', re.I)


def filename(value, limit=180):
    if not 2 <= limit <= 255:
        raise ValueError('Invalid filename limit')
    clean = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '_', value).strip(' .') or 'file'
    stem, dot, suffix = clean.rpartition('.')
    if not dot:
        stem, suffix = clean, ''
    ext = dot + suffix
    room = limit * 2 - len(ext.encode('utf-16-le'))
    if room < 2:
        raise ValueError('Extension exceeds limit')
    stem = stem.encode('utf-16-le')[:room].decode('utf-16-le', 'ignore').rstrip(' .') or '_'
    if DEVICES.fullmatch(stem.split('.')[0].rstrip()):
        stem = ('_' + stem)[:room // 2]
    return stem + ext
