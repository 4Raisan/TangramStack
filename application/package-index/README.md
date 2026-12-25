<h1><img src="assets/banner.svg" width="100%" alt="Compact Package Index"></h1>

Store searchable package names in a flat structure with prefix buckets for candidate lookup.

![Package names → Buckets → Storage → Prefix search](assets/architecture.svg)

## Use in your project

Copy [package_index.py](package_index.py) into your project. Build once from ASCII package names. Prefix search returns normalized names in sorted order. Construction uses a temporary set for deduplication, while the retained index uses one byte string per initial.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import package_index as api

index = api.PackageIndex(['Foo_bar', 'foo-bar', 'foot', 'other'])
assert index.search('FOO') == ['foo-bar', 'foot']
assert index.search('foo_', 1) == ['foo-bar']
assert not index.search('bar')
print('Passed')
```

## Source

Adapted from [PyPack · pypack_setup.py line 339](https://github.com/4Raisan/PyPack/blob/791ba07197c761e2dd9dcdfcb83470dab149586e/pypack_setup.py#L339) by Rashen Anupama (4Raisan). Inventory T130 · [MIT license](../../LICENSE).
