from math import isfinite, sqrt


def wilson_interval(correct, total, z=1.96):
    if not 0 <= correct <= total or not isfinite(z) or z <= 0:
        raise ValueError('Expected valid counts and a finite positive z-score')
    if total == 0:
        return None
    p = correct / total
    adjustment = z * z / total
    center = (p + adjustment / 2) / (1 + adjustment)
    half = z * sqrt((p * (1 - p) + adjustment / 4) / total) / (1 + adjustment)
    return (0 if correct == 0 else max(0, center - half),
            1 if correct == total else min(1, center + half))
