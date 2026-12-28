<h1><img src="assets/banner.svg" width="100%" alt="Bounded Image Navigation"></h1>

Move the current image index without crossing the first or last entry.

![Images → Navigation → Move → Render](assets/architecture.svg)

## Use in your project

Copy [bounded_image_navigation.py](bounded_image_navigation.py) into your project. Create a navigator after scanning images in the order you want to display. Use current on initial render and move with -1 or 1 in the button callbacks. None represents an empty collection. Load the returned path and retain the Tk image object in your renderer.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import bounded_image_navigation as api

empty = api.ImageNavigation([])
assert empty.current is None and empty.move(1) is None
assert not empty.can_go_forward and not empty.can_go_back
images = api.ImageNavigation(['a.png', 'b.jpg'])
assert images.move(-1) == 'a.png' and images.can_go_forward
assert images.move(1) == 'b.jpg' and images.can_go_back
assert not images.can_go_forward and images.move(1) == 'b.jpg'
assert images.move(-1) == 'a.png' and not images.can_go_back
print('Passed')
```

## Source

Adapted from [Tkinter-GUI-making- · Part-07-(Image Viewer).py line 15](https://github.com/4Raisan/Tkinter-GUI-making-/blob/a7ab1c10a61299e3d9d2b544eea96cd403685f6f/Part-07-%28Image%20Viewer%29.py#L15) by Rashen Anupama (4Raisan). Inventory T229 · [MIT license](../../LICENSE).
