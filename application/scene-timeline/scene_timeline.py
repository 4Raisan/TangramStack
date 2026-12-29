from bisect import bisect_right
from itertools import accumulate
from math import isfinite


def timeline(durations):
    lengths = list(durations)
    if not lengths or any(not isfinite(d) or d <= 0 for d in lengths):
        raise ValueError('Expected positive scene durations')
    ends = list(accumulate(lengths))

    def seek(time):
        if not isfinite(time):
            raise ValueError('Invalid time')
        time = min(ends[-1], max(0, time))
        i = min(bisect_right(ends, time), len(ends) - 1)
        return i, time - (ends[i - 1] if i else 0)

    return seek
