<h1><img src="assets/banner.svg" width="100%" alt="Display Picker"></h1>

Attach monitor names, primary status and pixel dimensions as explicit alternatives to window handles.

![Monitors → Identity → Label → Selection](assets/architecture.svg)

## Use in your project

Copy [display_picker.py](display_picker.py) into your project. Supply monitor tuples in physical pixels. Keep the source type in the selection key so a display cannot be confused with a window. Refresh on display changes and ask before capturing a whole screen.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import display_picker as api

items = api.picker([(7, 'Editor')], [('A', 1920, 1080, True), ('B', 900, 1600, False)])
assert items['window', 7] == 'Editor'
assert items['display', 'A'].endswith('(primary)')
assert items['display', 'B'] == 'B · 900 × 1600'
print('Passed')
```

## Source

Adapted from [Hannah · src/Program.cs line 285](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/Program.cs#L285) by Rashen Anupama (4Raisan). Inventory T057 · [MIT license](../../LICENSE).
