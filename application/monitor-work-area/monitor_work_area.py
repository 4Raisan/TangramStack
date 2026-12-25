import ctypes as c
from ctypes import wintypes as w


class MonitorInfo(c.Structure):
    _fields_ = [('size', w.DWORD), ('monitor', w.RECT),
                ('work', w.RECT), ('flags', w.DWORD)]


def work_area(hwnd):
    if not hwnd:
        return None
    user = c.WinDLL('user32', use_last_error=True)
    user.IsIconic.argtypes = [w.HWND]
    if user.IsIconic(hwnd):
        return None
    user.MonitorFromWindow.argtypes = [w.HWND, w.DWORD]
    user.MonitorFromWindow.restype = w.HANDLE
    monitor = user.MonitorFromWindow(hwnd, 2)
    info = MonitorInfo()
    info.size = c.sizeof(info)
    user.GetMonitorInfoW.argtypes = [w.HANDLE, c.POINTER(MonitorInfo)]
    if not monitor or not user.GetMonitorInfoW(monitor, c.byref(info)):
        raise c.WinError(c.get_last_error())
    box = info.work
    return box.left, box.top, box.right, box.bottom
