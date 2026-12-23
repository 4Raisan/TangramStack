def center(parent, monitor_at, desired, minimum=(1, 1)):
    x, y, width, height = parent
    left, top, right, bottom = monitor_at(x + width // 2, y + height // 2)
    space = right - left, bottom - top
    if min(width, height, *space, *desired, *minimum) <= 0:
        raise ValueError('All dimensions must be positive')
    limits = tuple(min(a, b) for a, b in zip(minimum, space, strict=True))
    w, h = (max(low, min(want, room))
            for low, want, room in zip(limits, desired, space, strict=True))
    return limits, (left + (space[0] - w) // 2, top + (space[1] - h) // 2, w, h)
