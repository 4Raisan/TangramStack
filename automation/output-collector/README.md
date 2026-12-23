<h1><img src="assets/banner.svg" width="100%" alt="Bounded Output Collector"></h1>

Keep only a capped prefix with a truncation marker while continuing to drain the child process pipe.

![Child pipe → Read chunks → Cap prefix → Drain to EOF](assets/architecture.svg)

## Use in your project

Copy [output_collector.py](output_collector.py) into your project. Use one reader per binary pipe or merge stderr into stdout to avoid a blocked child. The marker is additional to the payload limit. Decode the result with replacement for a split character.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import output_collector as api

from io import BytesIO

pipe = BytesIO(b'a' * 150000)
assert api.collect(pipe, 3, b'...') == b'aaa...'
assert pipe.tell() == 150000
assert api.collect(BytesIO(b'abc'), 3) == b'abc'
print('Passed')
```

## Source

Adapted from [J.E.A.N. · crates/jean-process/src/output.rs line 144](https://github.com/4Raisan/J.E.A.N./blob/3b34089c83e70cae16f4f1997b3d69f73fbb18b0/crates/jean-process/src/output.rs#L144) by Rashen Anupama (4Raisan). Inventory T151 · [MIT license](../../LICENSE).
