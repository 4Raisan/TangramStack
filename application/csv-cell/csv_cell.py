def cell(label):
    if not isinstance(label, str):
        raise TypeError('Expected text')
    for char in label:
        if char.isspace() or ord(char) < 32 or char in '\ufeff\u200b':
            continue
        if char in '=+-@':
            return "'" + label
        break
    return label
