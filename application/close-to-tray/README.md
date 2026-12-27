<h1><img src="assets/banner.svg" width="100%" alt="Close to Tray Preference"></h1>

Choose between hiding and quitting when the user closes the window.

![Close event → Tray → Window → Host](assets/architecture.svg)

## Use in your project

Copy [close_to_tray.py](close_to_tray.py) into your project. Read the current setting and tray readiness each time the window closes. Supply host callbacks that hide or quit the window. Keep an independent Quit action and a way to reopen the window from the tray.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import close_to_tray as api

events = []
for preference, ready in [(True, True), (True, False), (False, True), (False, False)]:
    api.close_window(preference, ready, hide=lambda: events.append('hide'),
                     quit=lambda: events.append('quit'))
assert events == ['hide', 'quit', 'quit', 'quit']
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/ui.py line 393](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/ui.py#L393) by Rashen Anupama (4Raisan). Inventory T188 · [MIT license](../../LICENSE).
