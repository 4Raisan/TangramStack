<h1><img src="assets/banner.svg" width="100%" alt="Theme Preview Renderer"></h1>

Render SVG assets in controlled light and dark browser viewports for repeatable screenshots.

![Local SVG → Browser → Theme → Capture](assets/architecture.svg)

## Use in your project

Copy [theme_preview.py](theme_preview.py) into your project. Install Playwright with pip install playwright and run playwright install chromium. Pass a fresh browser page and a trusted self-contained SVG. Use the same browser and fonts for comparisons. The example uses installed Microsoft Edge. Remove channel="msedge" to use bundled Chromium.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import theme_preview as api

from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright

with TemporaryDirectory() as root, sync_playwright() as pw:
    browser = pw.chromium.launch(channel="msedge")
    paths = api.previews(browser.new_page(), Path('assets/banner.svg'), root)
    assert all(path.read_bytes().startswith(bytes.fromhex('89504e47')) for path in paths)
    assert paths[0].read_bytes() != paths[1].read_bytes()
    browser.close()
print('Passed')
```

## Source

Adapted from [4Raisan · scripts/render_activity.py line 11](https://github.com/4Raisan/4Raisan/blob/dcf7b880785dbbc0a12bacf9ddedc26cfa9c1ab0/scripts/render_activity.py#L11) by Rashen Anupama (4Raisan). Inventory T204 · [MIT license](../../LICENSE).
