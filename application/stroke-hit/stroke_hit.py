from math import hypot


def hit(point, strokes, padding=0):
    x, y = point
    for key, width, points in reversed(strokes):
        for i, (a, b) in enumerate(points):
            c, d = points[max(0, i - 1)]
            u, v = c - a, d - b
            length2 = u*u + v*v
            t = ((x-a)*u + (y-b)*v) / length2 if length2 else 0
            t = max(0, min(1, t))
            if hypot(x-a-t*u, y-b-t*v) <= width / 2 + padding:
                return key
    return None
