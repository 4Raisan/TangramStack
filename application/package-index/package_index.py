import re


def normalize(name):
    return re.sub(r'[-_.]+', '-', name.strip().lower())


class PackageIndex:
    def __init__(self, names):
        buckets = {}
        for name in sorted({normalize(value) for value in names}):
            if re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
                buckets.setdefault(name[0], bytearray(b'\n')).extend(name.encode() + b'\n')
        self.buckets = {key: bytes(value) for key, value in buckets.items()}

    def search(self, prefix, limit=20):
        query = normalize(prefix)
        if not query or not query.isascii() or not re.fullmatch('[a-z0-9-]+', query):
            return []
        data = self.buckets.get(query[0], b'')
        needle = b'\n' + query.encode()
        results, offset = [], 0
        while len(results) < limit:
            pos = data.find(needle, offset)
            if pos < 0:
                break
            offset = data.index(b'\n', pos + 1)
            results.append(data[pos + 1:offset].decode())
        return results
