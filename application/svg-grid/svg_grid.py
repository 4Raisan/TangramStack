def validate(cells, expected, level, step=16, origin=(2, 2)):
    if step <= 0:
        raise ValueError('Invalid grid spacing')
    found = {}
    for cell in cells:
        x = int(cell.attrib['x']) - origin[0]
        y = int(cell.attrib['y']) - origin[1]
        position = (x // step, y // step)
        if min(x, y) < 0 or x % step or y % step or position in found:
            raise ValueError('Misaligned or duplicate cell')
        found[position] = level(cell)
    if found != expected:
        raise ValueError('Calendar cells differ from source data')
    return len(found)
