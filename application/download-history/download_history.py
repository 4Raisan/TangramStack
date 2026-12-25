from pathlib import Path


def completed(records, root, url, variant):
    folder = Path(root).resolve()
    for row in reversed(records):
        if (row['url'], row['variant']) != (url, variant):
            continue
        name = Path(row['path'])
        if name.anchor or '..' in name.parts:
            continue
        path = (folder / name).resolve()
        if path.is_relative_to(folder) and path.is_file():
            return path
    return None
