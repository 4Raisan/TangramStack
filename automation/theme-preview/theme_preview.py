from pathlib import Path


def previews(page, source, output, width=900, height=240):
    source = Path(source).resolve(strict=True)
    folder = Path(output)
    folder.mkdir(parents=True, exist_ok=True)
    page.set_viewport_size({'width': width, 'height': height})
    results = []
    for mode in ('light', 'dark'):
        page.emulate_media(color_scheme=mode, reduced_motion='reduce')
        page.goto(source.as_uri())
        page.evaluate('document.fonts.ready')
        target = folder / f'{source.stem}-{mode}.png'
        page.screenshot(path=str(target), animations='disabled', omit_background=True)
        results.append(target)
    return results
