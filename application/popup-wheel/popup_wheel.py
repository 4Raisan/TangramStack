def forward(message, wparam, point, bounds, on_wheel):
    if message != 0x020A or bounds is None:  # WM_MOUSEWHEEL
        return False
    x, y = point
    left, top, right, bottom = bounds
    if not (left <= x < right and top <= y < bottom):
        return False
    delta = (wparam >> 16) & 0xffff
    on_wheel(delta - 65536 if delta >= 32768 else delta)
    return True
