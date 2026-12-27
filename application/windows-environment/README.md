<h1><img src="assets/banner.svg" width="100%" alt="Windows Environment Block"></h1>

Produce an ordered UTF-16 environment block with the terminator expected by Windows process creation.

![Variables → Validation → Sort → Encode](assets/architecture.svg)

## Use in your project

Copy [windows_environment.py](windows_environment.py) into your project. For a Windows Unicode process launch, pass the bytes with CREATE_UNICODE_ENVIRONMENT. Supply all variables the child needs. Names use portable ASCII conventions. Values may contain Unicode and equals signs.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import windows_environment as api

block = api.encode({'Z': 'a=b', 'app': 'café'})
assert block.decode('utf-16-le') == 'app=café\0Z=a=b\0\0'
assert api.encode({}) == bytes(4)
print('Passed')
```

## Source

Adapted from [J.E.A.N. · crates/jean-process/src/env.rs line 35](https://github.com/4Raisan/J.E.A.N./blob/3b34089c83e70cae16f4f1997b3d69f73fbb18b0/crates/jean-process/src/env.rs#L35) by Rashen Anupama (4Raisan). Inventory T153 · [MIT license](../../LICENSE).
