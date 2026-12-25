def logical_height(bounds, window_pixels, window_units):
    _, top, _, bottom = bounds
    if bottom <= top or min(window_pixels, window_units) <= 0:
        raise ValueError("Expected positive heights")
    return (bottom - top) * window_units // window_pixels
