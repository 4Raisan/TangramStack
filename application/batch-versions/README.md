<h1><img src="assets/banner.svg" width="100%" alt="Batch Version Lookup"></h1>

Inspect installed versions for multiple packages as a group to avoid repeated interpreter calls.

![Requirements → Interpreter → Metadata → Result](assets/architecture.svg)

## Use in your project

Copy [batch_versions.py](batch_versions.py) into your project. Pass distribution names without version specifiers. Select a trusted Python interpreter for the target environment. Missing distributions return None. A broken interpreter or timeout raises separately.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import batch_versions as api

missing = 'uninstalled-example-8b51a697'
result = api.versions(['pip', missing, 'pip'])
assert len(result) == 2 and result[missing] is None
assert 'pip' in result
print('Passed')
```

## Source

Adapted from [PyPack · pypack_setup.py line 869](https://github.com/4Raisan/PyPack/blob/791ba07197c761e2dd9dcdfcb83470dab149586e/pypack_setup.py#L869) by Rashen Anupama (4Raisan). Inventory T133 · [MIT license](../../LICENSE).
