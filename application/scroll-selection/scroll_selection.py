def reveal(index, count, row_height, viewport, offset, padding=0):
    if count < 0 or padding < 0 or min(row_height, viewport) <= 0:
        raise ValueError("Invalid list geometry")
    limit = max(0, 2 * padding + count * row_height - viewport)
    if 0 <= index < count:
        top = padding + index * row_height
        if top < offset or row_height >= viewport:
            offset = top
        elif top + row_height > offset + viewport:
            offset = top + row_height - viewport
    return max(0, min(limit, offset))
