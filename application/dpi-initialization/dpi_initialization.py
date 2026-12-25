import ctypes
import sys


def enable():
    if sys.platform != 'win32':
        return False
    try:
        set_mode = ctypes.WinDLL('shcore').SetProcessDpiAwareness
        set_mode.argtypes = [ctypes.c_int]
        set_mode.restype = ctypes.c_long
        return set_mode(1) == 0
    except (AttributeError, OSError):
        try:
            return bool(ctypes.WinDLL('user32').SetProcessDPIAware())
        except (AttributeError, OSError):
            return False
