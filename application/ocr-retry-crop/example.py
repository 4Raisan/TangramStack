import ocr_retry_crop as api

from unittest.mock import Mock

frame = Mock(size=(800, 600))
result = api.enlarge_lower(frame, 1200)
frame.crop.assert_called_once_with((0, 210, 800, 600))
frame.crop.return_value.resize.assert_called_once_with((1200, 585))
assert api.enlarge_lower(frame, 700) is None
print('Passed')
