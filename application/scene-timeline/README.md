<h1><img src="assets/banner.svg" width="100%" alt="Seekable Scene Timeline"></h1>

Map an absolute playback position to a scene and local time for scrubbing or rendering.

![Durations → Index → Seek → Playback](assets/architecture.svg)

## Use in your project

Copy [scene_timeline.py](scene_timeline.py) into your project. Build once from positive finite durations in seconds. Seek with an absolute time. Internal boundaries belong to the next scene and the end holds the last frame.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import scene_timeline as api

seek = api.timeline([2, 3, 4])
assert seek(-1) == (0, 0)
assert seek(2) == (1, 0)
assert seek(15) == (2, 4)
assert seek(4) == (1, 2)
print('Passed')
```

## Source

Adapted from MotionGraphics · `explainer/index.html` line 500 by Rashen Anupama (4Raisan). Inventory T288 · [MIT license](../../LICENSE).
