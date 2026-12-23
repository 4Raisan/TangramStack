def fit_client(work, dpi, preferred=(648, 704), margins=(24, 48)):
    if dpi <= 0 or min(*work, *preferred) <= 0 or min(margins) < 0:
        raise ValueError('Invalid dimensions')
    scale = dpi / 96
    return tuple(max(1, min(round(size * scale), space - round(gap * scale)))
                 for space, size, gap in zip(work, preferred, margins, strict=True))
