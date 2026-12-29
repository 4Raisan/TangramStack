from collections import defaultdict
from unicodedata import normalize


def key(path):
    return normalize('NFC', path.replace('\\', '/').removeprefix('./'))


def index(paths):
    full, names = defaultdict(list), defaultdict(list)
    for path in paths:
        name = key(path)
        full[name].append(path)
        names[name.rsplit('/', 1)[-1]].append(path)

    def resolve(label):
        name = key(label)
        matches = (full if '/' in name else names).get(name, [])
        if len(matches) != 1:
            raise LookupError('ambiguous' if matches else 'missing')
        return matches[0]

    return resolve
