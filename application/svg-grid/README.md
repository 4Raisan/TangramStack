<h1><img src="assets/banner.svg" width="100%" alt="SVG Grid Consistency Check"></h1>

Compare cell positions and contribution levels with expected calendar data.

![SVG cells → Grid → Levels → Calendar](assets/architecture.svg)

## Use in your project

Copy [svg_grid.py](svg_grid.py) into your project. Pass parsed SVG rectangle elements for the calendar only. Provide a function to map each cell to its level and a dictionary keyed by column and row. Use native SVG coordinates without transforms. The check requires an exact match.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import svg_grid as api

from xml.etree.ElementTree import fromstring

cell = fromstring('<rect x="18" y="2" class="high"/>')
def level(rect):
    return {'high': 4}[rect.attrib['class']]

assert api.validate([cell], {(1, 0): 4}, level) == 1
try:
    api.validate([cell, cell], {(1, 0): 4}, level)
except ValueError:
    pass
else:
    raise AssertionError('Duplicate cell accepted')
print('Passed')
```

## Source

Adapted from [4Raisan · scripts/snake.py line 7](https://github.com/4Raisan/4Raisan/blob/dcf7b880785dbbc0a12bacf9ddedc26cfa9c1ab0/scripts/snake.py#L7) by Rashen Anupama (4Raisan). Inventory T205 · [MIT license](../../LICENSE).
