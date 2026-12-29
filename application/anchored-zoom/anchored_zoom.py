def zoom(view, anchor, requested, midpoint=None, limits=(0.25, 4)):
    scale, x, y = view
    low, high = limits
    if scale <= 0 or not 0 < low <= high:
        raise ValueError('Invalid zoom range')
    size = max(low, min(high, requested))
    a, b = anchor
    u, v = anchor if midpoint is None else midpoint
    return size, u - (a-x) * size / scale, v - (b-y) * size / scale
