from heapq import heappush, heapreplace


def largest(entries, limit=50):
    if type(limit) is not int or limit < 0:
        raise ValueError('Expected a nonnegative limit')
    if not limit:
        return []
    heap = []
    for i, (path, size) in enumerate(entries):
        if type(size) is not int or size < 0:
            raise ValueError('Invalid file size')
        item = (size, -i, path)
        if len(heap) < limit:
            heappush(heap, item)
        elif item > heap[0]:
            heapreplace(heap, item)
    return [(path, size) for size, _, path in sorted(heap, reverse=True)]
