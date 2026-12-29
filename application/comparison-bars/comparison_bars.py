from math import isfinite


def widths(values):
    values = list(values)
    known = [v for v in values if v is not None]
    if any(v < 0 or not isfinite(v) for v in known):
        raise ValueError('Expected finite nonnegative values')
    scale = max(known, default=0) or 1
    return [None if v is None else v / scale * 100 for v in values]
