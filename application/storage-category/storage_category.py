from pathlib import PureWindowsPath


def category(path, extensions, special, default='other'):
    name = PureWindowsPath(path).name.casefold()
    if name in special:
        return special[name]
    suffix = PureWindowsPath(name).suffix
    return extensions.get(suffix[1:], default) if suffix else default
