<h1><img src="assets/banner.svg" width="100%" alt="Conditional Update Button"></h1>

Show a sidebar update button only when the release check reports a newer version.

![Release check → UI thread → Available → Other states](assets/architecture.svg)

## Use in your project

Copy [conditional_update_button.py](conditional_update_button.py) into your project. Create the button in a dedicated Tk frame using the pack geometry manager. Call render on the UI thread for each state change. Your release checker owns version comparison and the download action.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import conditional_update_button as api

from unittest.mock import Mock

button = Mock()
for state in api.ReleaseState:
    api.render(button, state)
button.pack.assert_called_once_with(fill='x', pady=2)
assert button.pack_forget.call_count == 3
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/shell.py line 153](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/shell.py#L153) by Rashen Anupama (4Raisan). Inventory T189 · [MIT license](../../LICENSE).
