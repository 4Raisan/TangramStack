from colorsys import rgb_to_hsv


def distance(first, second, min_saturation=0.05):
    if not 0 <= min_saturation <= 1:
        raise ValueError('Invalid saturation threshold')
    hues = []
    for color in (first, second):
        if len(color) != 3 or any(not 0 <= c <= 255 for c in color):
            raise ValueError('Invalid RGB sample')
        h, s, _ = rgb_to_hsv(*(c / 255 for c in color))
        if not s or s < min_saturation:
            return None
        hues.append(h)
    delta = abs(hues[0] - hues[1])
    return min(delta, 1 - delta) * 360
