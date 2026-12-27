<h1><img src="assets/banner.svg" width="100%" alt="Scene Coverage Validator"></h1>

Check scene IDs and source references for structural gaps before rendering generated material.

![Plan → References → Coverage → Report](assets/architecture.svg)

## Use in your project

Copy [scene_coverage.py](scene_coverage.py) into your project. Pass normalized scene dictionaries with string IDs and lists of reference IDs. Use the result to block rendering when references are incomplete. Content quality still needs editorial review.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import scene_coverage as api

scenes = [{'id': 'intro', 'refs': ['a']}]
assert api.issues(scenes, ['a']) == []
scenes.append({'id': 'intro', 'refs': ['c']})
assert api.issues(scenes, ['a', 'b']) == [('invalid-id', 1), ('unknown', 'c'), ('missing', 'b')]
print('Passed')
```

## Source

Adapted from [LearningEdge · src-tauri/src/pipeline/coverage.rs line 14](https://github.com/4Raisan/LearningEdge/blob/89acef2d29b4863df41e3a96ee4101c6ef8fbccd/src-tauri/src/pipeline/coverage.rs#L14) by Rashen Anupama (4Raisan). Inventory T168 · [MIT license](../../LICENSE).
