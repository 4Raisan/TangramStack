<h1><img src="assets/banner.svg" width="100%" alt="Parent Monitor Centering"></h1>

Center a dialog on the monitor containing its parent and reduce its minimum size if space is limited.

![Parent center → Work area → Clamp dialog → Center window](assets/architecture.svg)

## Use in your project

Copy [dialog_centering.py](dialog_centering.py) into your project. Supply parent bounds as (x, y, width, height). The monitor callback takes a point and returns work-area edges (left, top, right, bottom). Apply the returned minimum before setting the dialog bounds. Use consistent pixel units.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import dialog_centering as api

def monitor(x, y):
    assert (x, y) == (-400, 200)
    return -800, 0, 0, 600

parent = (-500, 100, 200, 200)
assert api.center(parent, monitor, (400, 300))[1] == (-600, 150, 400, 300)
assert api.center(parent, monitor, (900, 700), (850, 640)) == ((800, 600), (-800, 0, 800, 600))
print('Passed')
```

## Source

Adapted from [NetCroc · src/netcroc/desktop.py line 69](https://github.com/4Raisan/NetCroc/blob/64f2253805123c94abc9a3ca537cec261f15caba/src/netcroc/desktop.py#L69) by Rashen Anupama (4Raisan). Inventory T182 · [MIT license](../../LICENSE).
