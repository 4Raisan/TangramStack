def edge_triggered(mode, point, rect, width=420, thickness=4):
    x, y = point
    left, top, right, bottom = rect
    if not (left <= x < right and top <= y < bottom):
        return False
    if mode == 'Left edge':
        return x - left < thickness
    if mode == 'Right edge':
        return right - 1 - x < thickness
    if mode == 'Top middle':
        return y - top < thickness and abs(x - (left + right) // 2) <= width // 2
    return mode == 'Static'
