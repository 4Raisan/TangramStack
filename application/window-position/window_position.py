def position(window, work):
    x, y, width, height = window
    left, top, right, bottom = work
    if min(width, height, right - left, bottom - top) <= 0:
        raise ValueError('Empty rectangle')
    return max(left, min(x, right - width)), max(top, min(y, bottom - height))
