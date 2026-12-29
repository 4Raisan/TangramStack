<h1><img src="assets/banner.svg" width="100%" alt="Storage Category Mapper"></h1>

Group disk usage by extension and special filenames, retaining an unknown category.

![Filename → Exceptions → Extension → Storage](assets/architecture.svg)

## Use in your project

Copy [storage_category.py](storage_category.py) into your project. Supply lowercase keys and extensions without a leading dot. Exact filenames take precedence. Use this for storage reporting only. An extension cannot verify file contents.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import storage_category as api

types = {'sys': 'drivers', 'mp4': 'media'}
special = {'pagefile.sys': 'system'}
assert api.category('C:/pagefile.SYS', types, special) == 'system'
assert api.category('a.b.MP4', types, special) == 'media'
assert api.category('.local', types, special) == 'other'
print('Passed')
```

## Source

Adapted from Nivini · `src/storage_scanner.cpp` line 71 by Rashen Anupama (4Raisan). Inventory T293 · [MIT license](../../LICENSE).
