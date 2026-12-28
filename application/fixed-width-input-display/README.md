<h1><img src="assets/banner.svg" width="100%" alt="Fixed-Width Input Display"></h1>

Keep the full input buffer while displaying only the last 20 characters.

![Keys → Buffer → Slice → Render](assets/architecture.svg)

## Use in your project

Copy [fixed_width_input_display.py](fixed_width_input_display.py) into your project. Bind display to a read-only label or entry. Use value for the complete input when submitting. Width counts Python characters and may differ from visible glyphs or display cells for emoji and other wide text.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import fixed_width_input_display as api

field = api.InputDisplay(width=4)
assert field.append('1234') == '1234'
assert field.append('56') == '3456' and field.value == '123456'
assert field.backspace() == '2345' and field.value == '12345'
assert field.clear() == field.value == ''
assert field.backspace() == ''
print('Passed')
```

## Source

Adapted from [tkinter_Calculator_project01.py · tkinter-Calculator.py line 22](https://github.com/4Raisan/tkinter_Calculator_project01.py/blob/04435646fee8f4c8464bcb9935f3ffe1a32caaad/tkinter-Calculator.py#L22) by Rashen Anupama (4Raisan). Inventory T232 · [MIT license](../../LICENSE).
