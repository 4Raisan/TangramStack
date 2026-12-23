<h1><img src="assets/banner.svg" width="100%" alt="Uniform Frame Detector"></h1>

Sample a 20 × 20 grid to reject flat frames.

![Image size → Sample grid → RGB tolerance → Flat frame?](assets/architecture.svg)

## Use in your project

Copy [uniform_frame.py](uniform_frame.py) into your project. Pass an RGB or RGBA image with Pillow-style size and getpixel methods. The default grid samples up to 400 points. Small features between samples can be missed. Solid frames can be intentional, so confirm before discarding them.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import uniform_frame as api

from unittest.mock import Mock

frame = Mock(size=(640, 480))
frame.getpixel.return_value = (12, 12, 12)
assert api.uniform(frame)
frame.getpixel.side_effect = lambda xy: (15, 12, 12) if xy == (639, 479) else (12, 12, 12)
assert not api.uniform(frame)
assert api.uniform(frame, tolerance=3)
print('Passed')
```

## Source

Adapted from [Hannah · src/WindowCapture.cs line 337](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/WindowCapture.cs#L337) by Rashen Anupama (4Raisan). Inventory T061 · [MIT license](../../LICENSE).
