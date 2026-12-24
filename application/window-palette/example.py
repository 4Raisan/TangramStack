import window_palette as api

from ctypes import cast, POINTER, c_uint32

values = {}
def record(hwnd, key, pointer, size):
    assert hwnd == 7 and size == 4
    values[key] = cast(pointer, POINTER(c_uint32)).contents.value
    return -1 if key == 36 else 0

status = api.apply(7, True, (1, 2, 3), (255, 255, 255), record)
assert values == {20: 1, 35: 0x030201, 36: 0xffffff}
assert status == {20: 0, 35: 0, 36: -1}
print('Passed')
