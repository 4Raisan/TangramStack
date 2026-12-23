def fit_image(image, maximum):
    width, height = image.size
    if any(type(n) is not int or n < 1 for n in (width, height, maximum)):
        raise ValueError('Expected positive pixel dimensions')
    longest = max(width, height)
    if longest <= maximum:
        return image
    size = tuple(max(1, side * maximum // longest) for side in (width, height))
    return image.resize(size)
