from pathlib import PurePosixPath as Path


def choose(paths, archive, preferred=None, conventional='_chat.txt'):
    expected = Path(archive).with_suffix('.txt').name.casefold()

    def rank(path):
        name = Path(path).name.casefold()
        return path == preferred, name == conventional.casefold(), name == expected

    return max(paths, key=rank, default=None)
