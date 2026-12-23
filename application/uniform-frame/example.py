import uniform_frame as api

from unittest.mock import Mock

frame = Mock(size=(640, 480))
frame.getpixel.return_value = (12, 12, 12)
assert api.uniform(frame)
frame.getpixel.side_effect = lambda xy: (15, 12, 12) if xy == (639, 479) else (12, 12, 12)
assert not api.uniform(frame)
assert api.uniform(frame, tolerance=3)
print('Passed')
