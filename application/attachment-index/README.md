<h1><img src="assets/banner.svg" width="100%" alt="Attachment Lookup Index"></h1>

Match normalized paths first, accept unique basenames and flag ambiguous files for review.

![Files → Normalize → Index → Lookup](assets/architecture.svg)

## Use in your project

Copy [attachment_index.py](attachment_index.py) into your project. Build once from archive paths. Resolve by explicit path or unique filename. Catch LookupError for ambiguous or missing references. Never use the result as an unchecked extraction path.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import attachment_index as api

find = api.index(['a/x', 'b/x', 'a/y'])
assert find('a/x') == 'a/x' and find('y') == 'a/y'
for label in ['x', 'z']:
    try:
        find(label)
    except LookupError:
        continue
    raise AssertionError(label)
print('Passed')
```

## Source

Adapted from Vision · `archive.js` line 102 by Rashen Anupama (4Raisan). Inventory T275 · [MIT license](../../LICENSE).
