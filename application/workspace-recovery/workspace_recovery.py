def recover(window, area, minimum=(900, 620)):
    x, y, width, height = window
    left, top, available_w, available_h = area
    if min(available_w, available_h, *minimum) <= 0:
        raise ValueError('Invalid workspace')
    small = min(minimum[0], available_w), min(minimum[1], available_h)
    width = min(available_w, max(width, small[0]))
    height = min(available_h, max(height, small[1]))
    x = max(left, min(x, left + available_w - width))
    y = max(top, min(y, top + available_h - height))
    return small, (x, y, width, height)
