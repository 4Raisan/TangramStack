<h1><img src="assets/banner.svg" width="100%" alt="Circular Hue Comparison"></h1>

Convert RGB samples to HSV and compare hues correctly across the red boundary.

![RGB pair → HSV → Circle → Distance](assets/architecture.svg)

## Use in your project

Copy [hue_distance.py](hue_distance.py) into your project. Supply two RGB triples. Choose a minimum saturation for the lighting conditions. A gray sample has no reliable hue and returns None.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import hue_distance as api

assert api.distance((255, 0, 4), (255, 4, 0)) < 2
assert api.distance((0, 0, 0), (255, 0, 0)) is None
assert api.distance((255, 0, 0), (0, 255, 255)) == 180
print('Passed')
```

## Source

Adapted from WB_Cam · `pen-tracker.js` line 3 by Rashen Anupama (4Raisan). Inventory T286 · [MIT license](../../LICENSE).
