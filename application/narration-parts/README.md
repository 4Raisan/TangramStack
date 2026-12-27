<h1><img src="assets/banner.svg" width="100%" alt="Narration Partitioner"></h1>

Split narration across several visual parts to keep text aligned with paginated scenes.

![Scene → Pages → Assignment → Output](assets/architecture.svg)

## Use in your project

Copy [narration_parts.py](narration_parts.py) into your project. Associate each page with zero-based sentence indices. Repeated references speak once at their first appearance. Unreferenced sentences cause a validation error so narration cannot disappear silently.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import narration_parts as api

assert api.partition(['intro', 'demo', 'end'], [[0, 1], [1, 2]]) == [['intro', 'demo'], ['end']]
try:
    api.partition(['missing'], [[]])
except ValueError:
    pass
else:
    raise AssertionError('Missing sentence accepted')
print('Passed')
```

## Source

Adapted from [LearningEdge · frontend/lib/renderer/layout.ts line 809](https://github.com/4Raisan/LearningEdge/blob/89acef2d29b4863df41e3a96ee4101c6ef8fbccd/frontend/lib/renderer/layout.ts#L809) by Rashen Anupama (4Raisan). Inventory T165 · [MIT license](../../LICENSE).
