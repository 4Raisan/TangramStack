import os
import subprocess


def launch(migration, server, *, run=subprocess.run, replace=os.execvp):
    if not migration or not server or isinstance(migration, str) or isinstance(server, str):
        raise ValueError('Expected two argument lists')
    run(migration, check=True)
    replace(server[0], server)
