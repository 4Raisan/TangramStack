<h1><img src="assets/banner.svg" width="100%" alt="OCR Retry Crop"></h1>

Crop and enlarge the lower portion of a frame for a second read of small text.

![Frame → Lower region → Scale → Retry](assets/architecture.svg)

## Use in your project

Copy [ocr_retry_crop.py](ocr_retry_crop.py) into your project. Call after an inconclusive OCR result with a Pillow image or compatible adapter. Pass the engine’s longest allowed side in pixels. Skip the retry when the helper returns None.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import ocr_retry_crop as api

from unittest.mock import Mock

frame = Mock(size=(800, 600))
result = api.enlarge_lower(frame, 1200)
frame.crop.assert_called_once_with((0, 210, 800, 600))
frame.crop.return_value.resize.assert_called_once_with((1200, 585))
assert api.enlarge_lower(frame, 700) is None
print('Passed')
```

## Source

Adapted from [Hannah · src/Recognition.cs line 79](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/Recognition.cs#L79) by Rashen Anupama (4Raisan). Inventory T064 · [MIT license](../../LICENSE).
