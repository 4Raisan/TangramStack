<h1><img src="assets/banner.svg" width="100%" alt="Conditional History Button"></h1>

Enable the history action when its prerequisite holds.

![Host → Button → Update → Invoke](assets/architecture.svg)

## Use in your project

Copy [conditional_history_button.py](conditional_history_button.py) into your project. Attach to a Tk or ttk button. Call refresh on the GUI thread whenever the prerequisite changes. Supply the action and readiness predicate from your app. Keep work inside the action short or dispatch it to a worker.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import conditional_history_button as api

from unittest.mock import Mock

button = Mock()
options = {}
button.configure.side_effect = lambda **changes: options.update(changes)
ready = False
action = Mock(return_value='history')
refresh = api.connect_history(button, lambda: ready, action)
assert options['state'] == 'disabled'
ready = True
refresh()
assert options['state'] == 'normal' and options['command']() == 'history'
ready = False
assert options['command']() is None and options['state'] == 'disabled'
action.assert_called_once_with()
print('Passed')
```

## Source

Adapted from [Git-Mate · Git-Mate.py line 37](https://github.com/4Raisan/Git-Mate/blob/abcc4df2a14f28e660b5695f9d66ed55118ba24e/Git-Mate.py#L37) by Rashen Anupama (4Raisan). Inventory T228 · [MIT license](../../LICENSE).
