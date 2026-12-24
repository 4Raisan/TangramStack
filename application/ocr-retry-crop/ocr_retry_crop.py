def enlarge_lower(frame, max_side):
    width, height = frame.size
    if min(width, height) < 120:
        return None
    top = int(height * 0.35)
    remaining = height - top
    scale = min(2.0, max_side / max(width, remaining))
    if scale <= 1:
        return None
    size = int(width * scale), int(remaining * scale)
    return frame.crop((0, top, width, height)).resize(size)
