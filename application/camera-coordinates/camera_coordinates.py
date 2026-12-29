def project(point, frame, viewport):
    x, y = point
    w, h = frame
    width, height = viewport
    if min(w, h, width, height) <= 0:
        raise ValueError('Invalid dimensions')
    scale = max(width / w, height / h)
    return width / 2 + (0.5 - x) * w * scale, height / 2 + (y - 0.5) * h * scale
