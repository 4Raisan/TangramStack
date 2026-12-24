import ctypes as c


def colorref(rgb):
    r, g, b = rgb
    if any(type(v) is not int or not 0 <= v <= 255 for v in (r, g, b)):
        raise ValueError("Expected three byte values")
    return r | (g << 8) | (b << 16)


def apply(hwnd, dark, caption, text, writer=None):
    if not hwnd:
        raise ValueError("Expected a window handle")
    fields = {20: int(bool(dark)), 35: colorref(caption), 36: colorref(text)}
    if writer is None:
        writer = c.WinDLL('dwmapi').DwmSetWindowAttribute
        writer.argtypes = [c.c_void_p, c.c_uint32, c.c_void_p, c.c_uint32]
        writer.restype = c.c_int32
    results = {}
    for key, value in fields.items():
        data = c.c_uint32(value)
        results[key] = writer(hwnd, key, c.byref(data), c.sizeof(data))
    return results
