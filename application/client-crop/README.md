<h1><img src="assets/banner.svg" width="100%" alt="Client Area Crop"></h1>

Map the client rectangle into a full-window capture to remove borders and title bars.

![Window → Client → Translate → Crop](assets/architecture.svg)

## Use in your project

Copy [client_crop.py](client_crop.py) into your project. Supply both rectangles as left, top, right, bottom in the same physical pixel space. Pass the returned box to an image crop method. Recapture if the window moved or DPI changed.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import client_crop as api

bounds = (-500, 20, 0, 420)
assert api.crop_box(bounds, (-495, 50, -5, 415), (500, 400)) == (5, 30, 495, 395)
try:
    api.crop_box(bounds, (-501, 20, 0, 420), (500, 400))
except ValueError:
    pass
else:
    raise AssertionError("Invalid crop accepted")
print('Passed')
```

## Source

Adapted from [Hannah · src/WindowCapture.cs line 229](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/WindowCapture.cs#L229) by Rashen Anupama (4Raisan). Inventory T060 · [MIT license](../../LICENSE).
