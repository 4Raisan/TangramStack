import ctypes as c
from contextlib import contextmanager
from ctypes import wintypes as w


@contextmanager
def instance(name):
    if not name or any(ch in name for ch in '\\\0'):
        raise ValueError("Expected an application name")
    kernel = c.WinDLL('kernel32', use_last_error=True)

    def bind(symbol, result, *args):
        fn = getattr(kernel, symbol)
        fn.argtypes, fn.restype = args, result
        return fn

    event = bind('CreateEventW', w.HANDLE, c.c_void_p, w.BOOL, w.BOOL, w.LPCWSTR)
    mutex = bind('CreateMutexW', w.HANDLE, c.c_void_p, w.BOOL, w.LPCWSTR)
    notify = bind('SetEvent', w.BOOL, w.HANDLE)
    wait = bind('WaitForSingleObject', w.DWORD, w.HANDLE, w.DWORD)
    close = bind('CloseHandle', w.BOOL, w.HANDLE)
    prefix = 'Local\\' + name
    signal = event(None, False, False, prefix + '.show')
    if not signal:
        raise c.WinError(c.get_last_error())
    try:
        c.set_last_error(0)
        marker = mutex(None, False, prefix + '.running')
        status = c.get_last_error()
        if not marker:
            raise c.WinError(status)
        try:
            if status == 183:  # ERROR_ALREADY_EXISTS
                if not notify(signal):
                    raise c.WinError(c.get_last_error())
                yield None
            else:
                def requested():
                    result = wait(signal, 0)
                    if result == 0xffffffff:
                        raise c.WinError(c.get_last_error())
                    return result == 0

                yield requested
        finally:
            close(marker)
    finally:
        close(signal)
