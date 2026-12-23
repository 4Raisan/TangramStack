<h1><img src="assets/banner.svg" width="100%" alt="DPI-Aware Window Sizing"></h1>

Clamp compact and expanded client dimensions against the current screen work area using device DPI.

![Monitor area → Scale at 96 DPI → Clamp margins → Client size](assets/architecture.svg)

## Use in your project

Copy [dpi_sizing.py](dpi_sizing.py) into your project. Pass monitor work dimensions in physical pixels and desired sizes in logical units. Recompute after DPI changes. Account for non-client borders separately.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import dpi_sizing as api

assert api.fit_client((1920, 1080), 144) == (972, 1008)
assert api.fit_client((400, 320), 96) == (376, 272)
print('Passed')
```

## Source

Adapted from [Hannah · src/Program.cs line 52](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/Program.cs#L52) by Rashen Anupama (4Raisan). Inventory T066 · [MIT license](../../LICENSE).
