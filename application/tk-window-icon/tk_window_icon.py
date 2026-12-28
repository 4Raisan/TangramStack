from pathlib import Path


def apply_icon(window, anchor, asset='assets/app.ico'):
    asset = Path(asset)
    if asset.is_absolute() or asset.suffix.lower() != '.ico' or '..' in asset.parts:
        raise ValueError('Expected a relative ICO asset path under the app directory')
    path = Path(anchor).resolve().parent / asset
    if not path.is_file():
        raise FileNotFoundError(path)
    window.iconbitmap(str(path))
    return path
