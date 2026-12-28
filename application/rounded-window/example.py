import rounded_window as api

released = []
for success in (True, False):
    native = (lambda *args: 42, lambda *args: success, released.append)
    assert api.apply(1, 640, 480, 24, native=native) == success
assert released == [42]
print('Passed')
