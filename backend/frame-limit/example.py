import frame_limit as api

guard = api.FrameLimit(3)
assert guard.feed(b'abc\nde\nx') == 1
assert guard.feed(b'yz') == 3
try:
    guard.feed(b'!')
except ValueError as error:
    assert 'large' in str(error)
else:
    raise AssertionError('Limit missed')
print('Passed')
