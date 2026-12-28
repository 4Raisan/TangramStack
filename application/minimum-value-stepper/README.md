<h1><img src="assets/banner.svg" width="100%" alt="Minimum-Value Stepper"></h1>

Change a read-only display with plus and minus controls and stop decrementing at one.

![Value → Buttons → Floor → Display](assets/architecture.svg)

## Use in your project

Copy [minimum_value_stepper.py](minimum_value_stepper.py) into your project. Pass a tkinter.IntVar to connect_stepper and wire the returned callbacks to plus and minus buttons. Bind the variable to the textvariable of a read-only widget. Keep writes through the returned callbacks so stored state and display stay aligned.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import minimum_value_stepper as api

from unittest.mock import Mock

display = Mock()
minus, plus = api.connect_stepper(display, initial=2, minimum=1)
assert [minus(), minus(), plus(), plus(), minus()] == [1, 1, 2, 3, 2]
assert [entry.args[0] for entry in display.set.call_args_list] == [2, 1, 1, 2, 3, 2]
print('Passed')
```

## Source

Adapted from [Git-Mate · Git-Mate.py line 112](https://github.com/4Raisan/Git-Mate/blob/abcc4df2a14f28e660b5695f9d66ed55118ba24e/Git-Mate.py#L112) by Rashen Anupama (4Raisan). Inventory T227 · [MIT license](../../LICENSE).
