<h1><img src="assets/banner.svg" width="100%" alt="OCR Image Sizing"></h1>

Scale a bitmap to the Windows OCR dimension limit before recognition.

![Input image → Check longest edge → Fit both axes → OCR input](assets/architecture.svg)

## Use in your project

Copy [ocr_sizing.py](ocr_sizing.py) into your project. Pass a Pillow-compatible image and the OCR engine’s maximum dimension in pixels. The original image is returned when it already fits. The example uses a small test double so it runs without an imaging library.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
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
```

## Source

Adapted from [Hannah · src/Recognition.cs line 59](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/Recognition.cs#L59) by Rashen Anupama (4Raisan). Inventory T063 · [MIT license](../../LICENSE).
