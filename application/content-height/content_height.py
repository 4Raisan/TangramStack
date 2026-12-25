from math import ceil


def desired_height(content, available, current, minimum=200, margin=48):
    if min(content, current, margin) < 0 or available <= margin or minimum <= 0:
        raise ValueError("Invalid layout dimensions")
    cap = available - margin
    target = min(cap, max(minimum, ceil(content + 1)))
    if abs(current - target) <= 1 and min(minimum, cap) <= current <= cap:
        return None
    return target
