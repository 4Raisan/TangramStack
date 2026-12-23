import window_capture as api

providers = [('primary', lambda h: None), ('backup', lambda h: b'frame')]
assert api.capture(8, lambda h: h == 8, providers) == (b'frame', 'backup')
try:
    api.capture(8, lambda h: False, providers)
except RuntimeError as error:
    assert 'unavailable' in str(error)
else:
    raise AssertionError('Invalid window accepted')
print('Passed')
