import ocr_sizing as api

from unittest.mock import Mock

image = Mock(size=(4000, 2000))
assert api.fit_image(image, 4000) is image
assert api.fit_image(image, 1000) is image.resize.return_value
image.resize.assert_called_once_with((1000, 500))
image.size = (1, 5000)
api.fit_image(image, 500)
image.resize.assert_called_with((1, 500))
print('Passed')
