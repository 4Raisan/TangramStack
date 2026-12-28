from random import Random


def split_indices(labels, sizes, seed=42):
    labels = list(labels)
    sizes = tuple(sizes)
    if (len(sizes) != 3 or any(type(size) is not int or size < 0 for size in sizes)
            or sum(sizes) != len(labels)):
        raise ValueError('Expected three sizes that partition all rows')
    pools = {}
    for index, label in enumerate(labels):
        pools.setdefault(label, []).append(index)
    rng = Random(seed)
    for pool in pools.values():
        rng.shuffle(pool)

    result = []
    remaining = len(labels)
    for size in sizes:
        selected = []
        if size:
            quotas = [divmod(len(pool) * size, remaining) for pool in pools.values()]
            shares = [whole for whole, _ in quotas]
            order = sorted(range(len(quotas)), key=lambda i: -quotas[i][1])
            for i in order[:size - sum(shares)]:
                shares[i] += 1
            for pool, count in zip(pools.values(), shares):
                selected.extend(pool[len(pool) - count:])
                del pool[len(pool) - count:]
        rng.shuffle(selected)
        result.append(selected)
        remaining -= size
    return tuple(result)
