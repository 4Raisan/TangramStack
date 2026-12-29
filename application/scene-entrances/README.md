<h1><img src="assets/banner.svg" width="100%" alt="Staggered Scene Entrances"></h1>

Give text and layers independent delays and easing from one scene clock.

![Layer → Delay → Ease → Style](assets/architecture.svg)

## Use in your project

Copy [scene_entrances.py](scene_entrances.py) into your project. Apply the returned opacity and translation to each layer on every seek. Use seconds for timing and pixels for distance. Set distance to zero for a fade only.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import scene_entrances as api

assert api.entrance(0, 2, 1) == (0, 30)
assert api.entrance(0.5, 0, 1, distance=40) == (0.5, 5)
assert api.entrance(5, 1, 1) == (1, 0)
print('Passed')
```

## Source

Adapted from MotionGraphics · `explainer/index.html` line 491 by Rashen Anupama (4Raisan). Inventory T287 · [MIT license](../../LICENSE).
