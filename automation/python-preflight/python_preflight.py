import os
from pathlib import Path
import sys
import sysconfig


def preflight(*, stdlib=None, packages=None, isolated=None):
    stdlib = Path(stdlib or sysconfig.get_path('stdlib'))
    target = Path(packages or sysconfig.get_path('purelib'))
    if isolated is None:
        isolated = sys.prefix != sys.base_prefix
    if not isolated and (stdlib / 'EXTERNALLY-MANAGED').is_file():
        return 'managed'
    while not target.exists() and target != target.parent:
        target = target.parent
    return 'writable' if target.is_dir() and os.access(target, os.W_OK) else 'read-only'
