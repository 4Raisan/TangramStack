from pathlib import Path
import os
import venv


def create(directory, with_pip=True):
    folder = Path(directory).expanduser().absolute()
    folder.mkdir(parents=True, exist_ok=False)
    venv.EnvBuilder(with_pip=with_pip).create(str(folder))
    relative = 'Scripts/python.exe' if os.name == 'nt' else 'bin/python'
    python = folder / relative
    if not python.is_file():
        raise FileNotFoundError(python)
    return python
