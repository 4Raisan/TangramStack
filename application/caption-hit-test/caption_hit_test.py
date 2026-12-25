HTCLIENT, HTCAPTION = 1, 2


def hit_test(default, point, strip, controls):
    x, y = point

    def contains(rect):
        left, top, right, bottom = rect
        return left <= x < right and top <= y < bottom

    if default == HTCLIENT and contains(strip) and not any(map(contains, controls)):
        return HTCAPTION
    return default
