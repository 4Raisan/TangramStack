<h1><img src="assets/banner.svg" width="100%" alt="Visible Window Filter"></h1>

Match top-level handles to allowed processes and drop hidden, minimized, transparent and tool windows.

![Desktop → Processes → Window flags → Picker](assets/architecture.svg)

## Use in your project

Copy [visible_windows.py](visible_windows.py) into your project. Pass a fresh top-level window snapshot from your desktop API. Recheck the selected handle and process before capturing because the OS can reuse both identifiers.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import visible_windows as api

item = api.Window(10, 1, "Meeting")
others = [api.Window(20, 2, "Other"), api.Window(30, 1, "Panel", tool=True),
          api.Window(40, 1, "Hidden", visible=False)]
assert list(api.candidates([*others, item, item], [1])) == [item]
assert not list(api.candidates([item], []))
print('Passed')
```

## Source

Adapted from [Hannah · src/Program.cs line 255](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/Program.cs#L255) by Rashen Anupama (4Raisan). Inventory T055 · [MIT license](../../LICENSE).
