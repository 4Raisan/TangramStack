<h1><img src="assets/banner.svg" width="100%" alt="Message Size Guard"></h1>

Cap each newline-delimited message independently, even when a read contains several frames.

![Byte chunks → Track partial → Reset at LF → Accept or stop](assets/architecture.svg)

## Use in your project

Copy [frame_limit.py](frame_limit.py) into your project. Create one guard per stream. Feed bytes before buffering or decoding. Close the connection on ValueError. The limit excludes line feeds and includes carriage returns.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import frame_limit as api

guard = api.FrameLimit(3)
assert guard.feed(b'abc\nde\nx') == 1
assert guard.feed(b'yz') == 3
try:
    guard.feed(b'!')
except ValueError as error:
    assert 'large' in str(error)
else:
    raise AssertionError('Limit missed')
print('Passed')
```

## Source

Adapted from [J.E.A.N. · crates/jean-acp/src/frames.rs line 241](https://github.com/4Raisan/J.E.A.N./blob/3b34089c83e70cae16f4f1997b3d69f73fbb18b0/crates/jean-acp/src/frames.rs#L241) by Rashen Anupama (4Raisan). Inventory T148 · [MIT license](../../LICENSE).
