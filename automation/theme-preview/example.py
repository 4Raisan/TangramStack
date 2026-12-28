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
