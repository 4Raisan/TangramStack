import monitor_work_area as api

import ctypes as c

desktop = c.WinDLL('user32').GetDesktopWindow
desktop.restype = c.c_void_p
left, top, right, bottom = api.work_area(desktop())
assert left < right and top < bottom
assert api.work_area(None) is None
print('Passed')
