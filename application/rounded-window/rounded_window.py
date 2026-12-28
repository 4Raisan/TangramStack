import ctypes as c
import os


def apply(hwnd, width, height, diameter, *, native=None):
    if not hwnd or min(width, height, diameter) < 1:
        return False
    if native is None:
        if os.name != 'nt':
            return False
        gdi = c.WinDLL('gdi32')
        create = gdi.CreateRoundRectRgn
        create.argtypes = [c.c_int] * 6
        create.restype = c.c_void_p
        assign = c.WinDLL('user32').SetWindowRgn
        assign.argtypes = [c.c_void_p, c.c_void_p, c.c_int]
        release = gdi.DeleteObject
        release.argtypes = [c.c_void_p]
    else:
        create, assign, release = native
    size = min(width, height, diameter)
    region = create(0, 0, width + 1, height + 1, size, size)
    if not region:
        return False
    transferred = False
    try:
        transferred = bool(assign(hwnd, region, 1))
        return transferred
    finally:
        if not transferred:
            release(region)
