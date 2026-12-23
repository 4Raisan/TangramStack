def uniform(image, grid=20, tolerance=0):
    width, height = image.size
    if type(grid) is not int or grid < 2 or not 0 <= tolerance <= 255:
        raise ValueError('Invalid grid or tolerance')
    if min(width, height) <= 0:
        return True

    def positions(length):
        count = min(grid, length)
        return (i * (length - 1) // max(1, count - 1) for i in range(count))

    first = image.getpixel((0, 0))[:3]
    for y in positions(height):
        for x in positions(width):
            pixel = image.getpixel((x, y))
            if any(abs(int(pixel[c]) - int(first[c])) > tolerance for c in range(3)):
                return False
    return True
