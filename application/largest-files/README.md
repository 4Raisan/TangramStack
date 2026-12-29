<h1><img src="assets/banner.svg" width="100%" alt="Streaming Largest Files"></h1>

Keep only the largest N files during a directory walk instead of sorting every path.

![Scanner → Heap → Order → Report](assets/architecture.svg)

## Use in your project

Copy [largest_files.py](largest_files.py) into your project. Feed (path, byte count) pairs from a directory walk. The heap retains at most N records. Equal sizes favor earlier entries. Skip inaccessible files in the caller.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import largest_files as api

files = [('tiny', 1), ('first', 8), ('second', 8), ('large', 9)]
assert api.largest(iter(files), 2) == [('large', 9), ('first', 8)]
assert api.largest(files, 0) == []
assert api.largest([]) == []
print('Passed')
```

## Source

Adapted from Nivini · `src/storage_scanner.cpp` line 294 by Rashen Anupama (4Raisan). Inventory T294 · [MIT license](../../LICENSE).
