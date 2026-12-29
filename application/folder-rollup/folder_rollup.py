def totals(rows):
    parents, result = [], []
    for i, (parent, size, files) in enumerate(rows):
        if parent is not None and (type(parent) is not int or not 0 <= parent < i):
            raise ValueError('Parent must precede child')
        if any(type(x) is not int or x < 0 for x in (size, files)):
            raise ValueError('Invalid direct counts')
        parents.append(parent)
        result.append((size, files, 1))
    for i in reversed(range(len(result))):
        parent = parents[i]
        if parent is not None:
            result[parent] = tuple(a + b for a, b in zip(result[parent], result[i]))
    return result
