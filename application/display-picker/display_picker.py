def picker(windows, displays):
    options = {("window", handle): title for handle, title in windows}
    for name, width, height, primary in displays:
        key = ("display", name)
        if not name or key in options or min(width, height) <= 0:
            raise ValueError("Expected a unique display name and positive dimensions")
        suffix = " (primary)" if primary else ""
        options[key] = f"{name} · {width} × {height}{suffix}"
    return options
