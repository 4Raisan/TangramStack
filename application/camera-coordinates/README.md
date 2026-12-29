<h1><img src="assets/banner.svg" width="100%" alt="Mirrored Camera Coordinates"></h1>

Map camera points to a mirrored, aspect-filled display while accounting for cropping.

![Camera → Scale → Crop → Screen](assets/architecture.svg)

## Use in your project

Copy [camera_coordinates.py](camera_coordinates.py) into your project. Pass normalized coordinates and (width, height) pairs. The preview must use centered cover scaling. Cropped points can land outside the viewport.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import camera_coordinates as api

assert api.project((0.5, 0.5), (16, 9), (10, 10)) == (5, 5)
assert api.project((0, 1), (20, 10), (10, 10)) == (15, 10)
print('Passed')
```

## Source

Adapted from WB_Cam · `app.js` line 70 by Rashen Anupama (4Raisan). Inventory T283 · [MIT license](../../LICENSE).
