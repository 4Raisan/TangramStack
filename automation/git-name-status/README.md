<h1><img src="assets/banner.svg" width="100%" alt="Git Rename and Copy Parser"></h1>

Parse Git name-status output and retain both paths for renames and copies.

![Git diff → Status → Paths → CI](assets/architecture.svg)

## Use in your project

Copy [git_name_status.py](git_name_status.py) into your project. Pass bytes from git diff --name-status -z -M -C. NUL delimiters preserve tabs and newlines in filenames. Each tuple contains the status, previous path and current path. Treat a deletion as a previous path only.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import git_name_status as api

assert api.changes(b'R100\0a\tb\0new\0D\0old\0') == [
    ('R100', 'a\tb', 'new'), ('D', 'old', None)]
assert api.changes(b'C080\0a\0b\0') == [('C080', 'a', 'b')]
try:
    api.changes(b'R100\0old\0')
except ValueError:
    pass
else:
    raise AssertionError('Missing destination accepted')
print('Passed')
```

## Source

Adapted from [Luxora · scripts/ci/plan-checks.mjs line 196](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/scripts/ci/plan-checks.mjs#L196) by Rashen Anupama (4Raisan). Inventory T251 · [MIT license](../../LICENSE).
