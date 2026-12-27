def panel_position(mode, size, rect, saved=None, inset=8):
    left, top, right, bottom = rect
    width, height = size
    if mode == 'Static' and saved is not None:
        x, y = saved
    else:
        x = left + (right - left - width) // 2
        y = top + (bottom - top - height) // 2
        if mode == 'Left edge':
            x = left + inset
        elif mode == 'Right edge':
            x = right - width - inset
        elif mode == 'Top middle':
            y = top + inset
        elif mode != 'Static':
            raise ValueError('Unknown panel mode')
    return (
        max(left, min(x, right - width)),
        max(top, min(y, bottom - height)),
    )
