<h1><img src="assets/banner.svg" width="100%" alt="Meeting Window Filter"></h1>

Filter candidate meeting windows by process, size and title before showing a preview.

![Window list → Owner and size → Exclude titles → Preview choices](assets/architecture.svg)

## Use in your project

Copy [meeting_window.py](meeting_window.py) into your project. Supply windows from a trusted process enumerator with client dimensions in pixels. Titles vary by locale. Confirm the preview with the user before capture.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import meeting_window as api

meeting = dict(title='Team meeting', process='Zoom.exe', visible=True, width=640, height=480)
windows = [meeting, dict(meeting, title='Zoom Chat'), dict(meeting, width=70)]
assert list(api.candidates(windows)) == [meeting]
print('Passed')
```

## Source

Adapted from [Hannah · src/Program.cs line 298](https://github.com/4Raisan/Hannah/blob/edbaa2c940b13f3eca2863ae5a16450b10a2c7f7/src/Program.cs#L298) by Rashen Anupama (4Raisan). Inventory T056 · [MIT license](../../LICENSE).
