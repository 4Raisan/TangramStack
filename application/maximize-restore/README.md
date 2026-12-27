<h1><img src="assets/banner.svg" width="100%" alt="Maximize and Restore Toggle"></h1>

Save the previous Tk geometry, fill the current monitor work area and switch the maximize glyph on restore.

![Title control → Monitor → Window → Button](assets/architecture.svg)

## Use in your project

Copy [maximize_restore.py](maximize_restore.py) into your project. Use from a Tk main thread after the window has been mapped. Supply work_area(window) and place(window, size, position) adapters. Use native placement for negative virtual desktop coordinates where Tk interprets minus offsets relative to the screen edge. The host owns monitor selection and handling topology changes while maximized.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import maximize_restore as api

class Window:
    value = '800x500+40+90'

    def geometry(self, value=None):
        if value is not None:
            self.value = value
        return self.value


class Button:
    def configure(self, **values):
        self.values = values


window, button = Window(), Button()
placements = []
def place(target, size, point):
    placements.append((target, size, point))
    target.geometry('1920x1040+0+40')

toggle = api.MaximizeToggle(window, lambda _: (0, 40, 1920, 1080), place, button)
assert toggle.toggle()
assert placements == [(window, (1920, 1040), (0, 40))]
assert button.values == {'text': '❐'}
assert not toggle.toggle()
assert window.geometry() == '800x500+40+90'
assert button.values == {'text': '□'}
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/desktop.py line 197](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/desktop.py#L197) by Rashen Anupama (4Raisan). Inventory T186 · [MIT license](../../LICENSE).
