<h1><img src="assets/banner.svg" width="100%" alt="Windows Filename Cleaner"></h1>

Remove illegal characters, guard device names and truncate a title while preserving its extension.

![Display name → Clean characters → Guard devices → Filename](assets/architecture.svg)

## Use in your project

Copy [windows_filename.py](windows_filename.py) into your project. Supply a single filename with its final extension. The budget counts UTF-16 units. Check the complete destination path separately and handle collisions at creation.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import windows_filename as api

assert api.filename('CON.txt') == '_CON.txt'
assert api.filename('a:b.txt') == 'a_b.txt'
assert api.filename('long-name.png', 7) == 'lon.png'
print('Passed')
```

## Source

Adapted from [YT-Duo · src/ytduo/naming.py line 44](https://github.com/4Raisan/YT-Duo/blob/85269718d55221f9e361a338d4db6d3baba8b93a/src/ytduo/naming.py#L44) by Rashen Anupama (4Raisan). Inventory T083 · [MIT license](../../LICENSE).
