<h1><img src="assets/banner.svg" width="100%" alt="Human-Readable File Size"></h1>

Format byte counts in readable units with consistent precision.

![Byte count → Units → Display → Label](assets/architecture.svg)

## Use in your project

Copy [file_size.py](file_size.py) into your project. Pass a nonnegative integer byte count or None for an unknown size. Units use powers of 1024. Keep the original integer for sorting and storage. Values beyond the largest unit stay in YiB.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import file_size as api

assert api.display_size(None) == 'Unknown'
assert api.display_size(0) == '0 B'
assert api.display_size(1536) == '1.5 KiB'
assert api.display_size(1024**2 - 1) == '1.0 MiB'
assert api.display_size(1024**4, 2) == '1.00 TiB'
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/engine.py line 70](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/engine.py#L70) by Rashen Anupama (4Raisan). Inventory T270 · [MIT license](../../LICENSE).
