<h1><img src="assets/banner.svg" width="100%" alt="ANSI Terminal Output Cleaner"></h1>

Remove ANSI terminal formatting from captured command output.

![Process → Sequences → Clean → Display](assets/architecture.svg)

## Use in your project

Copy [ansi_cleaner.py](ansi_cleaner.py) into your project. Pass complete decoded strings. Handles common color, cursor, erase and hyperlink controls. Buffer incomplete streaming sequences before calling. This removes formatting without emulating terminal cursor movement.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import ansi_cleaner as api

assert api.clean('\x1b[31mFailed\x1b[0m\x1b[2K') == 'Failed'
assert api.clean('\x1b]8;;https://example.org\x07docs\x1b]8;;\x07') == 'docs'
assert api.clean('line one\nline two') == 'line one\nline two'
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/engine.py line 65](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/engine.py#L65) by Rashen Anupama (4Raisan). Inventory T257 · [MIT license](../../LICENSE).
